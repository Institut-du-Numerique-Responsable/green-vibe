from __future__ import annotations

import importlib.util
import re
import unittest

from tests import REPO_ROOT
from green_vibe import rules as rules_mod

spec = importlib.util.spec_from_file_location("publish_wiki", REPO_ROOT / "scripts" / "publish-wiki.py")
wiki = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wiki)


def anchors(path):
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in re.findall(r"^#+ (.+)$", text, re.M)}


class TestDocs(unittest.TestCase):
    def test_every_page_is_published_in_both_languages(self):
        listed = {path for _, _, path, _, _ in wiki.load()}
        for folder in ("docs", "docs/fr"):
            on_disk = set((REPO_ROOT / folder).glob("*.md"))
            self.assertEqual({p for p in listed if p.parent == REPO_ROOT / folder}, on_disk)

    def test_pages_link_to_their_translation(self):
        for _, en, _, fr, _ in wiki.PAGES:
            self.assertIn(f"[Français](fr/{fr})", (REPO_ROOT / "docs" / en).read_text(encoding="utf-8"))
            self.assertIn(f"[English](../{en})", (REPO_ROOT / "docs/fr" / fr).read_text(encoding="utf-8"))

    def test_links_and_anchors_resolve(self):
        wiki.build()  # raises on a link to a missing file
        for _, _, path, _, _ in wiki.load():
            for target, anchor in re.findall(r"\]\((?!\w+:)([^)#\s]*)#([^)]+)\)", path.read_text(encoding="utf-8")):
                page = path.parent / target if target else path
                self.assertIn(anchor, anchors(page), f"{path.name} -> {target}#{anchor}")

    def test_guide_states_the_current_rule_counts(self):
        rules = rules_mod.load_rules(REPO_ROOT)
        families = [r["_family"] for r in rules]
        usage, tokens = families.count("usage"), families.count("tokens")
        lang = sum(f.startswith("lang-") for f in families)
        checked = sum((r.get("detect") or {}).get("automation", "none") != "none" for r in rules)
        for home in ("docs/README.md", "docs/fr/README.md"):
            text = (REPO_ROOT / home).read_text(encoding="utf-8")
            for count in (len(rules) - usage - tokens - lang, lang, usage, tokens):
                self.assertRegex(text, rf"\b{count}\b", home)
        self.assertIn(f"{checked} of the {len(rules)} rules",
                      (REPO_ROOT / "docs/read-an-audit.md").read_text(encoding="utf-8"))
        self.assertIn(f"{checked} des {len(rules)} règles",
                      (REPO_ROOT / "docs/fr/lire-un-audit.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
