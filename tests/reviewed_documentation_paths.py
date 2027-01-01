"""Classify current documentation extensions separately from frozen censuses."""

import json
from pathlib import Path, PurePosixPath
import re

# The existing public inventory owns direct docs children. Other namespaces
# retain their own reviewed contracts; this is not a recursive exception.
ILLUSTRATION_SUFFIXES = {".svg", ".png", ".jpg", ".jpeg", ".webp"}
INDEX = "docs/README.md"
MANIFEST = "evidence/profiles/docs.json"
FENCE = re.compile(r"(?ms)^\x60\x60\x60.*?^\x60\x60\x60\s*$|^~~~.*?^~~~\s*$")


def _linked(text: str, filename: str) -> bool:
    # Direct same-directory destinations only; examples in code, quotes or
    # comments are not navigation ownership. A local fragment is permitted.
    text = re.sub(r"(?s)<!--.*?-->", "", FENCE.sub("", text))
    text = re.sub(r"(?m)^[ \t]*>.*$", "", text)
    text = re.sub(r"(?s)(?<!\x60)(\x60+)(?!\x60).*?\1(?!\x60)", "", text)
    destination = r"(?:\./)?" + re.escape(filename) + r"(?:#[^\s)]+)?"
    return re.search(r"\[[^\]\n]+\]\(" + destination + r"\)", text) is not None


def documentation_role(path: str, tracked: set[str], root: Path) -> str | None:
    relative = PurePosixPath(path)
    if (relative.parent != PurePosixPath("docs") or relative.as_posix() != path
            or "\\" in path or relative.name.startswith(".")
            or path not in tracked or path == INDEX):
        return None
    suffix = relative.suffix
    if suffix != ".md" and suffix not in ILLUSTRATION_SUFFIXES:
        return None
    target = root / path
    if not target.is_file() or target.is_symlink():
        return None
    if INDEX not in tracked or MANIFEST not in tracked:
        return None
    if any(not (root / entry).is_file() or (root / entry).is_symlink()
           for entry in (INDEX, MANIFEST)):
        return None
    registered = set(json.loads((root / MANIFEST).read_text(encoding="utf-8"))["documents"])
    if INDEX not in registered:
        return None
    index = (root / INDEX).read_text(encoding="utf-8")
    if suffix == ".md":
        if path in registered and _linked(index, relative.name):
            return "CURRENT_PUBLIC_DOCUMENTATION"
        return None

    # An illustration belongs to the index itself or an indexed, registered,
    # tracked current guide. It has no executable or accepted-evidence role.
    if _linked(index, relative.name):
        return "CURRENT_PUBLIC_DOCUMENTATION_ILLUSTRATION"
    for owner in sorted(registered & tracked):
        guide = PurePosixPath(owner)
        if (guide.parent != relative.parent or guide.suffix != ".md"
                or owner == INDEX or not _linked(index, guide.name)):
            continue
        owner_file = root / owner
        if (owner_file.is_file() and not owner_file.is_symlink()
                and _linked(owner_file.read_text(encoding="utf-8"), relative.name)):
            return "CURRENT_PUBLIC_DOCUMENTATION_ILLUSTRATION"
    return None
