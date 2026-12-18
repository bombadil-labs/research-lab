"""Small experimental codecs for an already selected binary coarse field.

Modes: 0 marginal rescaled KT; 1 previous-row radius-two rescaled KT;
2 count and combinadic rank of causal hard-prediction error locations;
3 raw packed cells; 4 numerical CTW on five previous-row features.
No predictor state is learned from the literal first row.
No CA seed, generating rule, fitted table or target is available to decode.
The fixed decoder is shared format machinery, not included in file size.
"""
import math
import struct
import zlib

from ctw import CTW

HEADER = struct.Struct(">4sBIII")  # magic, mode, rows, columns, payload bytes
MASK, HALF, QUARTER = (1 << 32) - 1, 1 << 31, 1 << 30


class Bits:
    def __init__(self, data=None):
        self.data = bytearray() if data is None else bytearray(data)
        self.pos = 0

    def put(self, value, width=1):
        for shift in range(width - 1, -1, -1):
            if self.pos % 8 == 0:
                self.data.append(0)
            self.data[-1] |= ((value >> shift) & 1) << (7 - self.pos % 8)
            self.pos += 1

    def get(self, width=1):
        if self.pos + width > len(self.data) * 8:
            raise ValueError("truncated bitstream")
        value = 0
        for _ in range(width):
            value = (value << 1) | ((self.data[self.pos // 8] >> (7 - self.pos % 8)) & 1)
            self.pos += 1
        return value


class Arithmetic:
    def __init__(self, bits, decoding=False):
        self.bits, self.decoding = bits, decoding
        self.lo, self.hi, self.pending = 0, MASK, 0
        self.value = bits.get(32) if decoding else 0

    def emit(self, bit):
        self.bits.put(bit)
        for _ in range(self.pending):
            self.bits.put(1 - bit)
        self.pending = 0

    def symbol(self, counts, bit=None):
        cut = self.lo + (self.hi - self.lo + 1) * counts[0] // sum(counts)
        if self.decoding:
            bit = int(self.value >= cut)
        if bit:
            self.lo = cut
        else:
            self.hi = cut - 1
        while True:
            if self.hi < HALF:
                if not self.decoding:
                    self.emit(0)
            elif self.lo >= HALF:
                if not self.decoding:
                    self.emit(1)
                self.lo -= HALF
                self.hi -= HALF
                self.value -= HALF
            elif self.lo >= QUARTER and self.hi < 3 * QUARTER:
                self.pending += 1
                self.lo -= QUARTER
                self.hi -= QUARTER
                self.value -= QUARTER
            else:
                break
            self.lo *= 2
            self.hi = 2 * self.hi + 1
            if self.decoding:
                self.value = 2 * self.value + self.bits.get()
        return bit

    def finish(self):
        self.pending += 1
        self.emit(int(self.lo >= QUARTER))
        # Explicit, charged lookahead avoids silently reading beyond the payload.
        self.bits.put(0, 32)


def context(previous, column, mode):
    if mode == 0:
        return 0
    return sum(previous[(column + j - 2) % len(previous)] << j for j in range(5))


def update(counts, bit):
    counts[bit] += 2
    if sum(counts) >= 32768:
        counts[:] = [max(1, (n + 1) // 2) for n in counts]


def tree_context(previous, column):
    return tuple(previous[(column + offset) % len(previous)]
                 for offset in (0, -1, 1, -2, 2))


def rank_support(positions):
    return sum(math.comb(p, j + 1) for j, p in enumerate(positions))


def unrank_support(rank, count, width):
    positions = []
    upper = width - 1
    for j in range(count, 0, -1):
        lo, hi = j - 1, upper
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if math.comb(mid, j) <= rank:
                lo = mid
            else:
                hi = mid - 1
        positions.append(lo)
        rank -= math.comb(lo, j)
        upper = lo - 1
    return set(positions)


def encode(grid, mode=1):
    rows = [list(row) for row in grid]
    if mode not in (0, 1, 2, 3, 4) or not rows or not rows[0]:
        raise ValueError("nonempty grid and mode 0, 1, 2, 3 or 4 required")
    width = len(rows[0])
    if any(len(row) != width or any(x not in (0, 1) for x in row) for row in rows):
        raise ValueError("rectangular binary grid required")
    rows = [[int(x) for x in row] for row in rows]
    first, payload = Bits(), Bits()
    for bit in rows[0]:
        first.put(bit)
    coder = Arithmetic(payload) if mode in (0, 1, 4) else None
    tree = CTW() if mode == 4 else None
    tables = [[1, 1] for _ in range(1 if mode == 0 else 32)]
    for previous, row in zip(rows, rows[1:]):
        if mode == 3:
            for bit in row:
                payload.put(bit)
            continue
        errors = []
        for col, bit in enumerate(row):
            if tree is not None:
                features = tree_context(previous, col)
                coder.symbol(tree.counts(features), bit)
                tree.update(features, bit)
                continue
            counts = tables[context(previous, col, mode)]
            if coder:
                coder.symbol(counts, bit)
            elif bit != int(counts[1] > counts[0]):
                errors.append(col)
            update(counts, bit)
        if mode == 2:
            payload.put(len(errors), width.bit_length())
            choices = math.comb(width, len(errors))
            payload.put(rank_support(errors), (choices - 1).bit_length())
    if coder:
        coder.finish()
    crc = zlib.crc32(bytes(x for row in rows for x in row))
    return (HEADER.pack(b"GPC1", mode, len(rows), width, len(payload.data))
            + first.data + payload.data + struct.pack(">I", crc))


def decode(blob, max_cells=16_777_216):
    if len(blob) < HEADER.size + 4:
        raise ValueError("truncated header")
    magic, mode, height, width, size = HEADER.unpack_from(blob)
    if magic != b"GPC1" or mode not in (0, 1, 2, 3, 4) or not height or not width:
        raise ValueError("unsupported header")
    if height * width > max_cells:
        raise ValueError("grid exceeds decode limit")
    start = HEADER.size + (width + 7) // 8
    if len(blob) != start + size + 4:
        raise ValueError("incorrect payload length")
    first = Bits(blob[HEADER.size:start])
    rows = [[first.get() for _ in range(width)]]
    payload = Bits(blob[start:start + size])
    coder = Arithmetic(payload, True) if mode in (0, 1, 4) else None
    tree = CTW() if mode == 4 else None
    tables = [[1, 1] for _ in range(1 if mode == 0 else 32)]
    for _ in range(1, height):
        if mode == 3:
            rows.append([payload.get() for _ in range(width)])
            continue
        errors = set()
        if mode == 2:
            count = payload.get(width.bit_length())
            if count > width:
                raise ValueError("invalid support size")
            choices = math.comb(width, count)
            rank = payload.get((choices - 1).bit_length())
            if rank >= choices:
                raise ValueError("invalid support rank")
            errors = unrank_support(rank, count, width)
        row = []
        for col in range(width):
            if tree is not None:
                features = tree_context(rows[-1], col)
                bit = coder.symbol(tree.counts(features))
                tree.update(features, bit)
                row.append(bit)
                continue
            counts = tables[context(rows[-1], col, mode)]
            bit = (coder.symbol(counts) if coder
                   else int(counts[1] > counts[0]) ^ int(col in errors))
            row.append(bit)
            update(counts, bit)
        rows.append(row)
    crc = zlib.crc32(bytes(x for row in rows for x in row))
    if crc != struct.unpack_from(">I", blob, start + size)[0]:
        raise ValueError("decoded checksum mismatch")
    return rows
