"""Small deterministic JSON primitives. No credentials or inferred authority."""
from __future__ import annotations
import hashlib, json, re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import PurePosixPath
from typing import Any

class Rejected(ValueError): pass
class Conflict(Rejected): pass
class Unauthorized(Rejected): pass

ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9:_.@/+-]{0,199}$')
COMMIT = re.compile(r'^[0-9a-f]{40}$')
DIGEST = re.compile(r'^[0-9a-f]{64}$')

def canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)

def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()

def byte_digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()

def strict_json(raw: bytes | str) -> Any:
    def pairs(xs):
        out={}
        for k,v in xs:
            if k in out: raise Rejected('Duplicate JSON key: '+k)
            out[k]=v
        return out
    try:
        return json.loads(raw, object_pairs_hook=pairs,
                          parse_constant=lambda x: (_ for _ in ()).throw(Rejected('Nonfinite JSON')))
    except (ValueError, UnicodeError) as exc:
        raise Rejected('Invalid JSON') from exc

def ident(value: Any, what='id') -> str:
    if not isinstance(value,str) or not ID.fullmatch(value) or '..' in value:
        raise Rejected('Invalid '+what)
    return value

def text(value: Any, what='text', limit=12000) -> str:
    if not isinstance(value,str) or not value.strip() or len(value)>limit:
        raise Rejected('Invalid '+what)
    return value

def timestamp(value: Any) -> datetime:
    if not isinstance(value,str): raise Rejected('Timestamp required')
    try: t=datetime.fromisoformat(value.replace('Z','+00:00'))
    except ValueError as exc: raise Rejected('Invalid timestamp') from exc
    if t.tzinfo is None: raise Rejected('Timezone required')
    return t.astimezone(timezone.utc)

def iso(t: datetime) -> str:
    if t.tzinfo is None: raise Rejected('Timezone required')
    return t.astimezone(timezone.utc).isoformat().replace('+00:00','Z')

def path(value: Any) -> str:
    text(value,'path',500)
    p=PurePosixPath(value)
    if p.is_absolute() or '..' in p.parts or '\\' in value or str(p)!=value or value.startswith('-'):
        raise Rejected('Unsafe/noncanonical artifact path')
    return value

def ref(value: Any) -> dict:
    if not isinstance(value,dict) or set(value)!={'repository','commit','path'}:
        raise Rejected('Exact repository/commit/path reference required')
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',str(value['repository'])):
        raise Rejected('Invalid repository')
    if not COMMIT.fullmatch(str(value['commit'])): raise Rejected('Immutable commit required')
    path(value['path'])
    return dict(value)

@dataclass(frozen=True)
class Principal:
    id: str
    role: str
    def __post_init__(self):
        ident(self.id,'actor id')
        if self.role not in {'worker','health','front_desk','projector'}:
            raise Unauthorized('Unknown principal role')
