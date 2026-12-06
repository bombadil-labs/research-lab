"""Prepare private immutable archive cache objects; never import gateway code.

The bootstrap verifies this standalone script against trusted main before
running it with Python -I -B. All repository bytes arrive in private files.
The gateway's existing unpack remains the authority for complete state validity.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

PREFIX = 'lab/factory/storage/'
MAX_OBJECT_BYTES = 7_500_000
MAX_MANIFEST_BYTES = 32_000_000
MAX_STAGE_BYTES = 64_000_000
MAX_REFERENCES = 2_000
HEX40 = re.compile(r'[0-9a-f]{40}')
HEX64 = re.compile(r'[0-9a-f]{64}')
REFERENCE = re.compile(r'lab/factory/storage/(journal|task|outbox)/([0-9a-f]{64})\.json')


class CachePreparationError(ValueError):
    pass


def require(condition, reason):
    if not condition:
        raise CachePreparationError(reason)


def directory(path, create=False):
    path = Path(path)
    require(path.is_absolute() and '..' not in path.parts, 'Unsafe cache directory')
    if create and not os.path.lexists(path):
        path.mkdir(mode=0o700)
    info = path.lstat()
    require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid()
            and stat.S_IMODE(info.st_mode) == 0o700 and path.resolve() == path,
            'Cache directory must be private and direct')
    return path, info


def private_file(path, maximum, allow_patch_mode=False):
    info = path.lstat()
    allowed = (0o600, 0o644) if allow_patch_mode else (0o600,)
    require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
            and stat.S_IMODE(info.st_mode) in allowed and info.st_size < maximum,
            'Unsafe or oversized local cache input')
    if allow_patch_mode:
        os.chmod(path, 0o600)
    return path.read_bytes()


def stage_input(root, name):
    require(isinstance(name, str) and re.fullmatch(r'archive-(manifest|batch-[0-9]+)\.json', name),
            'Invalid private archive stage')
    path = root / name
    return path, json.loads(private_file(path, MAX_STAGE_BYTES, allow_patch_mode=True))


def exact_file(file, maximum):
    require(isinstance(file, dict) and file.get('encoding') == 'utf-8'
            and isinstance(file.get('content'), str)
            and isinstance(file.get('sha'), str) and HEX40.fullmatch(file['sha']),
            'Exact file bytes and actual blob identity required')
    raw = file['content'].encode('utf-8')
    require(len(raw) < maximum, 'Archive input exceeds its byte bound')
    if 'size' in file:
        require(type(file['size']) is int and file['size'] == len(raw), 'File size mismatch')
    actual = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
    require(actual == file['sha'], 'Git blob hash mismatch')
    return raw


def object_digest(raw):
    value = json.loads(raw)
    require(isinstance(value, dict), 'Archive object must be a JSON object')
    canonical = json.dumps(value, sort_keys=True, separators=(',', ':'),
                           ensure_ascii=False, allow_nan=False).encode('utf-8')
    return hashlib.sha256(canonical).hexdigest()


def references(manifest):
    require(isinstance(manifest, dict), 'Canonical manifest must be an object')
    meta = manifest.get('_storage')
    if meta is None:
        return []
    require(isinstance(meta, dict) and meta.get('schema') == 'lab-pool-storage-v1',
            'Unsupported archive manifest')
    require(isinstance(meta.get('journal_segments'), list)
            and isinstance(meta.get('task_segments'), dict)
            and isinstance(meta.get('outbox_segments'), dict), 'Invalid archive collections')
    groups = [('journal', meta['journal_segments']), ('task', meta['task_segments'].values()),
              ('outbox', meta['outbox_segments'].values())]
    found = {}
    for kind, group in groups:
        for descriptor in group:
            require(isinstance(descriptor, dict), 'Invalid archive descriptor')
            key, path = descriptor.get('sha256'), descriptor.get('path')
            require(isinstance(key, str) and HEX64.fullmatch(key)
                    and path == PREFIX + kind + '/' + key + '.json', 'Unsafe archive reference')
            found[path] = key
            require(len(found) <= MAX_REFERENCES, 'Archive preparation reference bound exceeded')
    return [{'path': path, 'sha256': found[path]} for path in sorted(found)]


def cache_path(cache, reference):
    match = REFERENCE.fullmatch(reference['path'])
    require(match and match.group(2) == reference['sha256'], 'Unsafe cache address')
    parent, _ = directory(cache / match.group(1), create=True)
    return parent / (match.group(2) + '.json')


def cache_matches(path, key):
    if not os.path.lexists(path):
        return False
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
            and stat.S_IMODE(info.st_mode) == 0o600, 'Unsafe cached archive')
    if info.st_size >= MAX_OBJECT_BYTES:
        return False
    try:
        return object_digest(path.read_bytes()) == key
    except (ValueError, UnicodeError, RecursionError):
        return False


def atomic_write(path, raw):
    if os.path.lexists(path):
        info = path.lstat()
        require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
                and stat.S_IMODE(info.st_mode) == 0o600, 'Unsafe cache publication target')
    fd, temporary = tempfile.mkstemp(prefix='.incoming-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as out:
            out.write(raw)
            out.flush()
            os.fsync(out.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.lexists(temporary):
            os.unlink(temporary)


def load_plan(root, cache, identity):
    plan = json.loads(private_file(root / 'archive-plan.json', 1_000_000))
    require(plan.get('schema') == 'lab-connector-archive-plan-v1'
            and plan.get('cache_dir') == str(cache)
            and plan.get('device') == identity.st_dev and plan.get('inode') == identity.st_ino,
            'Archive cache identity changed')
    return plan


def execute(operation, arguments):
    root, _ = directory(arguments['run_root'])
    cache, identity = directory(arguments['cache_dir'], create=operation == 'inspect')
    if operation == 'inspect':
        require(HEX40.fullmatch(arguments['source_commit']), 'Immutable coordination pin required')
        stage, payload = stage_input(root, arguments['stage'])
        raw = exact_file(payload['file'], MAX_MANIFEST_BYTES)
        refs = references(json.loads(raw))
        missing = [ref for ref in refs if not cache_matches(cache_path(cache, ref), ref['sha256'])]
        plan = {'schema': 'lab-connector-archive-plan-v1', 'cache_dir': str(cache),
                'source_commit': arguments['source_commit'], 'device': identity.st_dev,
                'inode': identity.st_ino, 'references': refs, 'initial_hits': len(refs)-len(missing),
                'missing': [ref['path'] for ref in missing]}
        require(not os.path.lexists(root / 'archive-plan.json'), 'Archive plan already exists')
        atomic_write(root / 'archive-plan.json', (json.dumps(plan) + '\n').encode())
        stage.unlink()
        return {'referenced': len(refs), 'reused': plan['initial_hits'], 'missing_count': len(missing)}
    plan = load_plan(root, cache, identity)
    if operation == 'batch':
        start = arguments['start']
        require(type(start) is int and 0 <= start < len(plan['missing']), 'Invalid archive batch offset')
        expected = {ref['path']: ref for ref in plan['references']}
        return {'start': start, 'total': len(plan['missing']),
                'files': [expected[path] for path in plan['missing'][start:start+8]]}
    if operation == 'publish':
        stage, payload = stage_input(root, arguments['stage'])
        files = payload.get('files')
        require(isinstance(files, list) and 1 <= len(files) <= 8, 'Invalid archive batch')
        expected = {ref['path']: ref for ref in plan['references']}
        checked, seen = [], set()
        for item in files:
            path = item.get('path')
            require(path in expected and path not in seen, 'Unreferenced or duplicate archive download')
            seen.add(path)
            reference = expected[path]
            raw = exact_file(item['file'], MAX_OBJECT_BYTES)
            require(object_digest(raw) == reference['sha256'], 'Archive content address mismatch')
            checked.append((cache_path(cache, reference), raw))
        for path, raw in checked:
            atomic_write(path, raw)
        stage.unlink()
        return {'published': len(checked)}
    require(operation == 'finish', 'Unsupported archive preparation operation')
    for reference in plan['references']:
        require(cache_matches(cache_path(cache, reference), reference['sha256']),
                'Referenced cache object missing or corrupt')
    return {'source_commit': plan['source_commit'], 'referenced': len(plan['references']),
            'reused': plan['initial_hits'], 'downloaded': len(plan['references'])-plan['initial_hits']}


if __name__ == '__main__':
    try:
        require(sys.flags.isolated and sys.dont_write_bytecode, 'Isolated no-bytecode execution required')
        print(json.dumps(execute(sys.argv[1], json.loads(sys.argv[2]))))
    except (CachePreparationError, OSError, ValueError, KeyError, TypeError, RecursionError):
        print(json.dumps({'error': 'Archive cache preparation failed'}))
        sys.exit(1)
