"""Approved exact path correspondence for dated live-path coverage checks.

Historical ledgers retain their original recorded path and blob identities.
Only current-path comparisons resolve the one presentation-only rename;
current Markdown inventory, immutable evidence and all other path gates
continue to operate on actual tracked paths.
"""

_RELOCATED_LIVING_PATHS = {
    ".github/README.md": ".github/INDEX.md",
}


def reviewed_successor_path(path):
    """Resolve only the explicitly reviewed living guide's current path."""
    return _RELOCATED_LIVING_PATHS.get(path, path)


def reviewed_successor_paths(paths):
    return {reviewed_successor_path(path) for path in paths}
