"""Candidate certificate for Rule 58 observed through Rule 232.

Python 3.10+ with standard library only. The state k represents four
consecutive pairs of source bits in base four, most significant first.
Each row is a bitset of possible end vertices. Run without -O.
"""

from itertools import product


def shrink(rule, word):
    """Apply an ECA to a finite word, dropping both boundary cells."""
    return tuple((rule >> (4 * a + 2 * b + c)) & 1
                 for a, b, c in zip(word, word[1:], word[2:]))


def history(five):
    return shrink(232, five)[1], shrink(232, shrink(58, five))[0]


def target(seven):
    return shrink(232, shrink(58, shrink(58, seven)))[0]


def vertex(word):
    # Letters 0,1,2,3 encode the ordered pairs 00,01,10,11.
    return sum(d << (2 * i) for i, d in enumerate(reversed(word)))


def relations():
    """Build observed agreement, mismatch and three-edge target relations."""
    agree, differ = [0] * 256, [0] * 256
    for w in product(range(4), repeat=5):
        x = tuple(s >> 1 for s in w)
        y = tuple(s & 1 for s in w)
        out = agree if history(x) == history(y) else differ
        out[vertex(w[:4])] |= 1 << vertex(w[1:])

    # Store target-violating three-edge paths by endpoints, grouped by
    # which of the three observed pairs at -1, 0, 1 disagree.
    violations = {(): [], (-1,): [], (0,): [], (1,): []}
    for w in product(range(4), repeat=7):
        x = tuple(s >> 1 for s in w)
        y = tuple(s & 1 for s in w)
        if target(x) == target(y):
            continue
        seen = tuple(i - 1 for i in range(3)
                     if history(x[i:i + 5]) != history(y[i:i + 5]))
        if seen in violations:
            violations[seen].append((vertex(w[:4]), vertex(w[3:])))
    return agree, differ, violations


def compose(left, right):
    rows = []
    for destinations in left:
        out = 0
        while destinations:
            low = destinations & -destinations
            out |= right[low.bit_length() - 1]
            destinations -= low
        rows.append(out)
    return rows


def closes(paths, back):
    return any((back[end] >> start) & 1 for start, end in paths)


def verify_rings():
    A, J, V = relations()
    powers = [[1 << i for i in range(256)]]
    for _ in range(23):
        powers.append(compose(powers[-1], A))
    assert powers[23] == powers[11]
    assert len(V[()]) == 196

    # No collision when every observed site agrees. N = k + 3.
    for k in range(23):
        assert not closes(V[()], powers[k]), ("full", k)

    # Omit one of the three central observations. N >= 6.
    for j in (-1, 0, 1):
        for k in range(3, 23):
            assert closes(V[(j,)], powers[k]), ("central", j, k)

    # Omit a site in the return path. N = a + b + 4.
    count = 0
    for a in range(23):
        left = compose(powers[a], J)
        for b in range(23):
            if a + b >= 2:
                assert closes(V[()], compose(left, powers[b])), ("other", a, b)
                count += 1
    assert count == 526
    print("Boolean powers agree at 11 and 23. No full-history collision.")
    print("Single omitted sites: 60 central checks and 526 return checks.")
    print("Three-edge counts:", {k: len(v) for k, v in V.items()})


def direct_checks():
    """Separate small-ring control using explicit Boolean formulas."""
    def step(x):
        # For rule 58, use the right bit if left=0, else negate the center.
        return tuple(1 - c if x[i - 1] else x[(i + 1) % len(x)]
                     for i, c in enumerate(x))

    def majority(x):
        return tuple(int(x[i - 1] + c + x[(i + 1) % len(x)] >= 2)
                     for i, c in enumerate(x))

    # Check both six-site examples in the note, including the hidden T track.
    for source, first, second, third, mask in (
        ("000000", "000000", "000000", "000000", "000000"),
        ("000100", "000000", "000100", "101010", "010001"),
        ("001001", "000000", "111111", "111111", "100100"),
        ("010010", "000000", "111111", "111111", "001001"),
    ):
        x = tuple(map(int, source))
        y = step(x)
        z = step(y)
        rows = (majority(x), majority(y), majority(z), tuple(a ^ b for a, b in zip(x, z)))
        assert tuple("".join(map(str, row)) for row in rows) == (first, second, third, mask)

    for n in range(1, 13):
        records = {}
        for x in product((0, 1), repeat=n):
            y = step(x)
            key = tuple(zip(majority(x), majority(y)))
            bit = majority(step(y))[0]
            assert records.setdefault(key, bit) == bit, ("direct collision", n)

        def sufficient(sites):
            found = {}
            for row, bit in records.items():
                key = tuple(row[i] for i in sites)
                if found.setdefault(key, bit) != bit:
                    return False
            return True

        radius = next(r for r in range(n // 2 + 1) if sufficient(range(-r, r + 1)))
        assert radius == ((0, 1, 0, 1)[n - 1] if n <= 4 else n // 2)
        if n >= 6:
            for j in range(n):
                assert not sufficient([i for i in range(n) if i != j]), (n, j)
    print("Direct enumeration: all sources at widths 1 through 12 passed.")


def fields(five):
    """Two-frame observation plus candidate one-bit source-side fields."""
    y = shrink(58, five)
    z = shrink(58, y)[0]
    d = tuple(a ^ b for a, b in zip(five[1:4], y))
    x = five[2]
    return {
        "history": history(five),
        "X": x,
        "EX": y[1],
        "E2X": z,
        "F0": x ^ five[3],
        "F1": 1 ^ x ^ five[1],
        "D": d[1],
        "T": x ^ z,
        "G": y[1] ^ z ^ shrink(58, d)[0],
    }


def local_table(name, radius, omit_frame=None):
    """Return the number of keys, or None at a conflicting output."""
    half = max(radius + 2, 3)
    table = {}
    for word in product((0, 1), repeat=2 * half + 1):
        key = []
        for i in range(half - radius, half + radius + 1):
            f = fields(word[i - 2:i + 3])
            pair = f["history"]
            kept = pair if omit_frame is None else pair[1 - omit_frame]
            key.append((kept, f[name]))
        bit = target(word[half - 3:half + 4])
        if table.setdefault(tuple(key), bit) != bit:
            return None
    return len(table)


def verify_locality():
    expected = {
        "X": (3, 779), "EX": (2, 207), "E2X": (1, 65),
        "F0": (3, 836), "F1": (3, 820), "T": (1, 68), "G": (3, 900),
    }
    for name, (radius, keys) in expected.items():
        assert local_table(name, radius - 1) is None, name
        assert local_table(name, radius) == keys, name
        print(f"{name:3} minimum radius {radius}, {keys} attained keys")

    # Neither observed frame can be dropped wholesale for the T read at radius one.
    for omitted in (0, 1):
        assert local_table("T", 1, omitted) is None

    # The September witness, including all tail phases and all seam windows.
    # The words in the middle have length 7 + 2. Their center of interest
    # is the fourth bit of the seven-bit block, at index 15.
    def unpack(middle, right):
        return tuple(map(int, "0011" * 3 + middle + right * 4))

    x = unpack("001110100", "100")
    y = unpack("001111001", "001")
    for i in range(len(x) - 4):
        a, b = fields(x[i:i + 5]), fields(y[i:i + 5])
        assert (a["history"], a["D"]) == (b["history"], b["D"]), i
    assert (target(x[12:19]), target(y[12:19])) == (1, 0)
    print("Full-line pair: history and D agree, central targets 1 and 0.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Rerun without -O to enable all checks.")
    verify_rings()
    direct_checks()
    verify_locality()
