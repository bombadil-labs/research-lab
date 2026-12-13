#!/usr/bin/env python3
"""Validate imported raw artifact hashes; no mathematical verification."""
from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent.parent
catalog=json.loads((root/'catalog.json').read_text())
for item in catalog['files']:
    p=root/item['file']
    assert p.is_file(),item['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'],item['file']
print(f"Verified {len(catalog['files'])} imported artifacts against manifest")
