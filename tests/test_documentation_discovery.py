import json
import tempfile
import unittest
from pathlib import Path
from evidence.documentation import audit_documents
from evidence.discovery import discover_repositories

class DocumentationDiscoveryTests(unittest.TestCase):
    def test_discovery_is_unapproved_and_safe(self):
        value=discover_repositories('bioinformatics-workflow',retrieve=lambda _:{'items':[{'full_name':'foo/research','description':'Example','default_branch':'main'}]})
        self.assertEqual(value['candidates'][0]['approved'],False)
        self.assertEqual(value['candidates'][0]['status'],'DISCOVERY_ONLY')
        with self.assertRaises(ValueError):
            discover_repositories('bad topic')

    def test_local_links_and_traversal(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/'index.md').write_text('[valid](notes.md) [bad](missing.md) [remote](https://example.org/guide)')
            (root/'notes.md').write_text('# Notes')
            result=audit_documents(root,['index.md','../elsewhere.md'])
            self.assertEqual(len(result.external_links),1)
            self.assertEqual(len(result.issues),2)

    def test_public_architecture_navigation_has_local_heading_targets(self):
        """Keep the newly added README overview routes navigable without parsing Mermaid."""
        root = Path(__file__).resolve().parents[1]
        readme = (root / "README.md").read_text(encoding="utf-8")
        index = (root / "docs/README.md").read_text(encoding="utf-8")
        # These exact headings own the published document entry points. This
        # tests their fragment contracts rather than claiming generic Markdown
        # anchor compatibility or validating scientific content.
        for title, fragment, source, prefix in (
            ("Architecture at a glance / 架构与学科一览",
             "architecture-at-a-glance--架构与学科一览", index, "../README.md"),
            ("Reusable research methodology",
             "reusable-research-methodology", index, "../README.md"),
            ("General categories and scientific domains",
             "general-categories-and-scientific-domains", readme, ""),
        ):
            with self.subTest(fragment=fragment):
                self.assertIn("## " + title, readme.splitlines())
                self.assertIn("(" + prefix + "#" + fragment + ")", source)

        # The two diagrams are in existing Markdown (no unclassified asset),
        # with readable source fallback. Rendering is a separate browser check.
        for heading in ("Architecture at a glance / 架构与学科一览",
                        "Reusable research methodology"):
            section = readme.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0]
            self.assertEqual(section.count("\x60" * 3 + "mermaid"), 1)
            self.assertIn("flowchart ", section)
            self.assertIn("\n" + "\x60" * 3 + "\n", section)

    def test_repo_documentation_manifest(self):
        root=Path(__file__).resolve().parents[1]
        files=json.loads((root/'evidence/profiles/docs.json').read_text())['documents']
        report=audit_documents(root,files)
        self.assertEqual(report.issues,(), '\n'.join(report.issues))

if __name__=='__main__': unittest.main()
