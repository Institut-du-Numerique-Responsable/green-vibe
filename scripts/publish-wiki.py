#!/usr/bin/env python3
"""Copy docs/ to the GitHub wiki. docs/ stays the source.

Usage: publish-wiki.py [--push]   (without --push: print the pages it would write)
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/Institut-du-Numerique-Responsable/green-vibe"
LANGS = {"en": "English", "fr": "Français"}
SECTIONS = {"use": {"en": "Use", "fr": "Utiliser"}, "contribute": {"en": "Contribute", "fr": "Contribuer"}}
# (section, docs/<file>, menu label, docs/fr/<file>, menu label). The wiki has
# one flat namespace: a page is named after its label.
PAGES = [
    ("use", "README.md", "Home", "README.md", "Accueil"),
    ("use", "installation.md", "Installation", "installation.md", "Installer"),
    ("use", "usage.md", "Usage", "utilisation.md", "Utilisation"),
    ("use", "read-an-audit.md", "Read an audit", "lire-un-audit.md", "Lire un audit"),
    ("use", "recipes.md", "Recipes", "recettes.md", "Recettes"),
    ("use", "frameworks.md", "Frameworks", "referentiels.md", "Référentiels"),
    ("use", "token-sobriety.md", "Token sobriety", "sobriete-des-tokens.md", "Sobriété des tokens"),
    ("use", "faq.md", "FAQ", "questions-frequentes.md", "Questions fréquentes"),
    ("contribute", "maintenance.md", "Contributing", "maintenance.md", "Contribuer"),
    ("contribute", "write-a-rule.md", "Write a rule", "ecrire-une-regle.md", "Écrire une règle"),
    ("contribute", "rules.md", "Rule base", "regles.md", "Base de règles"),
    ("contribute", "validators.md", "Validators", "validateurs.md", "Validateurs"),
    ("contribute", "architecture.md", "Plugin architecture", "architecture.md", "Architecture du plugin"),
]


def load():
    """Yield (language, section, path, label, wiki page name) for each page."""
    for section, en, en_label, fr, fr_label in PAGES:
        home = en == "README.md"
        yield "en", section, ROOT / "docs" / en, en_label, "Home" if home else en_label.replace(" ", "-")
        yield "fr", section, ROOT / "docs/fr" / fr, fr_label, "Français" if home else fr_label.replace(" ", "-")


def build():
    pages = list(load())
    names = {path: name for _, _, path, _, name in pages}
    if len({name.lower() for name in names.values()}) != len(pages):
        raise ValueError("Two pages share the same wiki name")
    files = {}
    for _, _, path, _, name in pages:
        def link(match):
            target = Path(os.path.normpath(path.parent / match[1]))
            anchor = match[2] or ""
            if target in names:
                return f"]({names[target]}{anchor})"
            if not target.exists():
                raise ValueError(f"{path.relative_to(ROOT)}: broken link {match[1]}")
            return f"]({REPO}/blob/main/{target.relative_to(ROOT)}{anchor})"

        body = re.sub(r"\A# .*\n+", "", path.read_text(encoding="utf-8"))  # the wiki prints the page name
        files[name + ".md"] = re.sub(r"\]\((?!\w+:|#)([^)#\s]+)(#[^)]*)?\)", link, body)
    menu = []
    for lang, title in LANGS.items():
        menu.append(f"### {title}")
        for section, labels in SECTIONS.items():
            links = [f"- [{label}]({name})" for la, sec, _, label, name in pages if (la, sec) == (lang, section)]
            menu.append(f"**{labels[lang]}**\n\n" + "\n".join(links))
    files["_Sidebar.md"] = "\n\n".join(menu) + "\n"
    files["_Footer.md"] = (f"[Institut du Numérique Responsable](https://institutnr.org/) · [GitHub]({REPO}) · "
                           f"[Source]({REPO}/tree/main/docs) · CC BY 4.0\n")
    return files


def main():
    files = build()
    if "--push" not in sys.argv:
        print("\n".join(files))
        return
    with tempfile.TemporaryDirectory() as tmp:
        def git(*args):
            return subprocess.run(["git", "-C", tmp, *args], check=True, capture_output=True, text=True).stdout
        subprocess.run(["git", "clone", "-q", REPO + ".wiki.git", tmp], check=True)
        for old in Path(tmp).glob("*.md"):
            old.unlink()
        for name, text in files.items():
            (Path(tmp) / name).write_text(text, encoding="utf-8")
        git("add", "-A")
        if not git("status", "--porcelain"):
            print("OK - wiki already up to date")
            return
        for key in ("user.name", "user.email"):
            git("config", key, subprocess.run(["git", "-C", str(ROOT), "config", key], check=True,
                                              capture_output=True, text=True).stdout.strip())
        git("commit", "-q", "-m", "Update from docs")
        git("push", "-q")
        print(f"OK - {len(files)} files pushed to the wiki")


if __name__ == "__main__":
    main()
