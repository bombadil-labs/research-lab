"""Extract the frozen cohort from an explicitly supplied, hash-pinned archive."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--archive', type=Path, required=True)
args = parser.parse_args()


def require(ok, message):
    if not ok:
        raise ValueError(message)


protocol_bytes = (HERE/'protocol.json').read_bytes()
selection_bytes = (HERE/'selection.json').read_bytes()
require(sha256(protocol_bytes).hexdigest() ==
        '751ce16ff8170f5bd6dda916df28d7aaf3c15048bc6c7f20da5f35e3b32aa9a5', 'Protocol changed')
require(sha256(selection_bytes).hexdigest() ==
        'bc453615c6822e3398dce50d3be317d7cbccb3a347d5d0306d5c4c896ef1248f', 'Selection changed')
protocol, selection = json.loads(protocol_bytes), json.loads(selection_bytes)
require(sha256(args.archive.read_bytes()).hexdigest() == protocol['source']['archive_sha256'],
        'Archive hash mismatch')
count = 0
with zipfile.ZipFile(args.archive) as archive:
    require(sha256(archive.read(protocol['source']['csv_member'])).hexdigest() ==
            protocol['source']['csv_sha256'], 'CSV hash mismatch')
    for row in selection['records']:
        if row['status'] != 'SELECTED':
            continue
        name = row['local_file']
        require(Path(name).name == name and '/' not in name and '\\' not in name,
                'Expected a local filename')
        data = archive.read(row['member'])
        require(len(data) == row['bytes'] and sha256(data).hexdigest() == row['sha256'],
                'Member size/hash mismatch')
        destination = HERE/name
        if destination.exists():
            require(destination.read_bytes() == data, 'Refusing to replace different existing data')
        else:
            destination.write_bytes(data)
        count += 1
print(json.dumps({'status': 'PASS', 'verified_selected_members': count}))
