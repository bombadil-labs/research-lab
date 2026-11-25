"""One private repository, with a current locator and a historical name alias.

Never rewrite immutable evidence to rename a repository. The legacy namespace
keeps existing graph/method identities stable; requests use the actual host name.
"""
from machine import require

CANONICAL_REPOSITORY = 'bombadil-labs/research-lab'
LEGACY_REPOSITORY = 'bombadil-labs/ym-frontier-lab'
REPOSITORY_ID = '1457475334'
REPOSITORY_NAMES = frozenset({CANONICAL_REPOSITORY, LEGACY_REPOSITORY})
PROVENANCE_REPOSITORY = LEGACY_REPOSITORY


def is_lab_repository(value):
    return isinstance(value, str) and value in REPOSITORY_NAMES


def runtime_repository(environment):
    """Actions supplies the immutable ID even while the repository is renamed."""
    name = environment.get('GITHUB_REPOSITORY')
    require(is_lab_repository(name) and environment.get('GITHUB_REPOSITORY_ID') == REPOSITORY_ID,
            'Wrong repository identity')
    return name


def identity_ref(ref):
    """Compare aliases without changing input bytes or method-content digests."""
    out = dict(ref)
    if is_lab_repository(out.get('repository')):
        out['repository'] = PROVENANCE_REPOSITORY
    return out


def same_ref(left, right):
    return identity_ref(left) == identity_ref(right)
