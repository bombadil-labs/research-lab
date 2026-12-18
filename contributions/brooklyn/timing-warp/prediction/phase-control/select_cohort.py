"""Frozen metadata-only cohort selection. Does not parse MIDI timing."""
import csv
from fractions import Fraction as F
from hashlib import sha256
import io
import json
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PIN = '751ce16ff8170f5bd6dda916df28d7aaf3c15048bc6c7f20da5f35e3b32aa9a5'
protocol_bytes = (HERE/'protocol.json').read_bytes()
if sha256(protocol_bytes).hexdigest() != PIN:
    raise ValueError('Protocol changed')
p = json.loads(protocol_bytes)
archive = ROOT/p['source']['archive_path']
if sha256(archive.read_bytes()).hexdigest() != p['source']['archive_sha256']:
    raise ValueError('Archive changed')
if (HERE/'selection.json').exists():
    raise ValueError('Refusing to overwrite selection')
with zipfile.ZipFile(archive) as z:
    raw = z.read(p['source']['csv_member'])
    if sha256(raw).hexdigest() != p['source']['csv_sha256']:
        raise ValueError('Metadata changed')
    rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8'))))
    drummers = sorted({r['drummer'] for r in rows} - {'drummer1'})
    records = []
    for drummer in drummers:
        eligible = [r for r in rows if r['drummer'] == drummer
                    and r['split'] == 'train' and r['beat_type'] == 'beat'
                    and r['time_signature'] == '4-4' and 'eval' not in r['session'].lower()
                    and F(r['bpm']) > 0
                    and F(r['duration']) >= F(128*60)/F(r['bpm'])+1]
        eligible.sort(key=lambda r: r['midi_filename'])
        if not eligible:
            records.append(dict(drummer=drummer, eligible_count=0, status='NO_ELIGIBLE_METADATA'))
            continue
        selected = eligible[0]
        member = 'groove/'+selected['midi_filename']
        data = z.read(member)
        local = 'performance-'+str(len(records))+'.mid'
        (HERE/local).write_bytes(data)
        records.append(dict(drummer=drummer, eligible_count=len(eligible), status='SELECTED',
                            metadata=selected, member=member, local_file=local,
                            bytes=len(data), sha256=sha256(data).hexdigest()))
receipt = dict(protocol_sha256=PIN, archive_sha256=p['source']['archive_sha256'],
               csv_sha256=p['source']['csv_sha256'], metadata_rows=len(rows),
               selection_script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
               records=records, timing_parsed=False, model_outcomes_examined=False)
(HERE/'selection.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'metadata_rows':len(rows), 'records':records, 'timing_parsed':False}))
