"""Current documentation roles: real ownership, not a blanket docs exception."""

import base64
import json
from pathlib import Path
import tempfile
import unittest

from reviewed_documentation_paths import documentation_role


class CurrentDocumentationRoleTests(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)
        self.tracked = set()
        self.write("docs/README.md", "[Architecture](ARCHITECTURE.md)\n[New guide](new-guide.md)\n")
        self.write("docs/ARCHITECTURE.md", "[Overview](overview.svg)\n![Detail](detail.png)\n")
        self.write("docs/new-guide.md", "# New guide\n")
        self.write("docs/overview.svg", '<svg xmlns="http://www.w3.org/2000/svg"><title>Overview</title></svg>')
        self.write("docs/detail.png", base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j0ioAAAAASUVORK5CYII="))
        self.write("evidence/profiles/docs.json", json.dumps({"documents": [
            "docs/README.md", "docs/ARCHITECTURE.md", "docs/new-guide.md",
        ]}))

    def write(self, path, body):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body.encode("utf-8") if isinstance(body, str) else body)
        self.tracked.add(path)

    def role(self, path):
        return documentation_role(path, self.tracked, self.root)

    def test_current_guide_and_illustrations_with_live_owners(self):
        self.assertEqual(self.role("docs/new-guide.md"), "CURRENT_PUBLIC_DOCUMENTATION")
        for asset in ("docs/overview.svg", "docs/detail.png"):
            with self.subTest(asset=asset):
                self.assertEqual(self.role(asset), "CURRENT_PUBLIC_DOCUMENTATION_ILLUSTRATION")

    def test_missing_ownership_and_unregistered_guides_are_not_admitted(self):
        self.write("docs/orphan.svg", "<svg/>")
        self.write("docs/unregistered.md", "[Orphan](orphan.svg)")
        self.write("docs/README.md", "[Unregistered](unregistered.md)\n[Guide](new-guide.md)\n")
        for path in ("docs/orphan.svg", "docs/unregistered.md", "docs/overview.svg"):
            with self.subTest(path=path):
                self.assertIsNone(self.role(path))
        self.write("docs/README.md", "~~~markdown\n[Guide](new-guide.md)\n~~~\n<!-- [Guide](new-guide.md) -->\n")
        self.assertIsNone(self.role("docs/new-guide.md"))

    def test_examples_do_not_own_but_same_directory_fragments_do(self):
        self.write("docs/README.md", "\x60[Guide](new-guide.md)\x60\n> [Guide](new-guide.md)\n")
        self.assertIsNone(self.role("docs/new-guide.md"))
        self.write("docs/README.md", "[Guide](./new-guide.md#section)\n[Architecture](ARCHITECTURE.md#overview)\n")
        self.assertEqual(self.role("docs/new-guide.md"), "CURRENT_PUBLIC_DOCUMENTATION")
        self.assertEqual(self.role("docs/overview.svg"), "CURRENT_PUBLIC_DOCUMENTATION_ILLUSTRATION")

    def test_other_roles_and_missing_files_remain_outside_this_classification(self):
        for path in ("data/overview.svg", "framework/docs/extra.md",
                     "docs/provenance/new-guide.md", "docs/unknown.py",
                     ".github/workflows/new.yml", "docs/subdir/new-guide.md"):
            self.write(path, "not a current direct-child documentation object")
            self.assertIsNone(self.role(path))
        (self.root / "docs/overview.svg").unlink()
        self.assertIsNone(self.role("docs/overview.svg"))

    def test_symlink_is_not_a_documentation_asset(self):
        (self.root / "docs/overview.svg").unlink()
        try:
            (self.root / "docs/overview.svg").symlink_to(self.root / "docs/detail.png")
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation is unavailable")
        self.assertIsNone(self.role("docs/overview.svg"))


if __name__ == "__main__":
    unittest.main()
