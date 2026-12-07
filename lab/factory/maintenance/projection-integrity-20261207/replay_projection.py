"""Replay the December 6 projection input using only local immutable Git objects.

Run from a full clone containing the fixture's commits. All projector writes
remain in memory. There is no network access, canonical mutation or research
execution. Missing history fails explicitly instead of substituting evidence.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'lab/factory/engine'))
from machine import require
from projection_cache import (CATALOG_PATH, CURSOR_PATH, GRAPH_PATH, POLICY,
                              SOURCE_PATHS, project_verified)
from runner import project_outbox
from state_store import unpack


class HistoricalGit:
    def __init__(self, fixture):
        self.fixture = fixture
        self.main_reads = 0
        self.cache = {}
        self.writes = {}

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=ROOT)

    def head(self, branch):
        if branch == 'main':
            self.main_reads += 1
            field = 'source_commit' if self.main_reads <= 2 else 'advanced_main_commit'
            return self.fixture[field]
        require(branch == 'research/project-coordination', 'Unexpected replay branch')
        return self.fixture['state_commit']

    @staticmethod
    def blob(raw):
        return hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()

    def read(self, ref, path):
        # A mutable source read would defeat the regression's immutable snapshot.
        require(ref != 'main', 'Projector attempted an unpinned source read')
        if ref == 'research/project-coordination':
            ref = self.fixture['state_commit']
        if ref == self.fixture['state_commit'] and path in self.writes:
            raw = (json.dumps(self.writes[path]) + '\n').encode()
            return raw.decode(), self.blob(raw)
        if (ref, path) not in self.cache:
            # Missing cursor in early history is legitimate, but no other
            # missing immutable object may turn into an empty input.
            if path == CURSOR_PATH:
                exists = subprocess.run(['git', 'cat-file', '-e', ref + ':' + path],
                                        cwd=ROOT, stdout=subprocess.DEVNULL,
                                        stderr=subprocess.DEVNULL)
                if exists.returncode:
                    return None, None
            raw = self.git('show', ref + ':' + path)
            sha = self.git('rev-parse', ref + ':' + path).decode().strip()
            require(sha == self.blob(raw), 'Historical Git blob mismatch')
            self.cache[ref, path] = raw.decode(), sha
        return self.cache[ref, path]

    def json(self, ref, path):
        text, sha = self.read(ref, path)
        return (None if text is None else json.loads(text)), sha

    def put(self, branch, path, body, sha=None, message=None):
        require(branch == 'research/project-coordination' and
                path in {GRAPH_PATH, CATALOG_PATH, CURSOR_PATH},
                'Replay attempted a non-projection mutation')
        self.writes[path] = deepcopy(body)


def main():
    fixture = json.loads((ROOT / 'lab/factory/tests/fixtures/'
                         'projection-main-move-20261206.json').read_text())
    api = HistoricalGit(fixture)
    changed = api.git('diff', '--name-only', fixture['source_commit'],
                      fixture['advanced_main_commit']).decode().splitlines()
    require(changed == fixture['changed_paths'], 'Historical main changes differ')
    for ref in (fixture['source_commit'], fixture['advanced_main_commit']):
        for path in SOURCE_PATHS:
            _, sha = api.read(ref, path)
            require(sha == fixture['source_blobs'][path], 'Historical source pin differs')
    manifest, _ = api.json(fixture['state_commit'], 'lab/factory/POOL.json')
    state = unpack(manifest, lambda path: api.json(fixture['state_commit'], path)[0])
    require(state['revision'] == fixture['state_revision'], 'Historical state revision differs')
    result = project_verified(api, state, {'graph_projection_policy': POLICY}, project_outbox)
    historical, _ = api.json(fixture['output_commit'], GRAPH_PATH)
    require(result['digest'] == fixture['output_graph_digest'], 'Replayed graph digest differs')
    require(api.writes[GRAPH_PATH] == historical, 'Replayed graph differs from recorded output')
    cursor = api.writes[CURSOR_PATH]
    require(cursor['source_commit'] == fixture['source_commit'] and
            cursor['verified_main_commit'] == fixture['advanced_main_commit'],
            'Replay did not exercise the recorded main move')
    print(json.dumps({'status': 'verified', 'state_revision': state['revision'],
                      'graph_digest': result['digest'],
                      'historical_graph_matches': True,
                      'immutable_objects_read': len(api.cache),
                      'writes': 'in-memory projections only'}, indent=2))


if __name__ == '__main__':
    main()
