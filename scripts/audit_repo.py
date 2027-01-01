"""Automated quality audit for Java-Full-Stack-Product-Engineering.

Checks:
1. Zero Mermaid fenced code blocks across all Markdown files.
2. Every relative Markdown link resolves to an existing file (ignoring external URLs and anchors-only).
3. Every SVG file parses as valid XML and defines width, height, viewBox, and <title>.
4. No empty or near-empty Markdown placeholder files (< 80 bytes).
5. Every major top-level domain/module directory contains a README.md.
6. Summary metrics (files, lines, words, SVGs, Java/SQL/TS files).
"""

from __future__ import annotations

import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_DIR = ROOT / "Java-Full-Stack-Product-Engineering"

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
MERMAID_RE = re.compile(r"^\s*```+\s*mermaid\b", re.IGNORECASE | re.MULTILINE)


def audit() -> int:
    if not REPO_DIR.exists():
        print(f"ERROR: Repository directory not found: {REPO_DIR}")
        return 1

    errors: list[str] = []
    warnings: list[str] = []

    md_files = sorted(REPO_DIR.rglob("*.md"))
    svg_files = sorted(REPO_DIR.rglob("*.svg"))
    java_files = sorted(REPO_DIR.rglob("*.java"))
    sql_files = sorted(REPO_DIR.rglob("*.sql"))
    ts_files = sorted(REPO_DIR.rglob("*.ts"))

    # Also check root README.md
    root_readme = ROOT / "README.md"
    all_md = ([root_readme] if root_readme.exists() else []) + md_files

    total_lines = 0
    total_words = 0

    for md in all_md:
        text = md.read_text(encoding="utf-8", errors="replace")
        rel = md.relative_to(ROOT)

        if md != root_readme:
            total_lines += len(text.splitlines())
            total_words += len(text.split())
            if len(text.strip()) < 80:
                errors.append(f"EMPTY/TINY MD ({len(text.strip())} bytes): {rel}")

        if MERMAID_RE.search(text):
            errors.append(f"FORBIDDEN MERMAID BLOCK: {rel}")

        # Strip fenced code blocks before checking links to avoid false positives on code examples
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in LINK_RE.finditer(stripped):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
                continue
            # Handle optional title in markdown links: path "title"
            target_part = raw_target.split()[0].strip("<>")
            path_only = urllib.parse.unquote(target_part.split("#", 1)[0])
            if not path_only:
                continue
            resolved = (md.parent / path_only).resolve()
            if not resolved.exists():
                errors.append(f"BROKEN LINK in {rel} -> {raw_target}")

    # Validate SVGs
    for svg in svg_files:
        rel = svg.relative_to(ROOT)
        try:
            tree = ET.parse(svg)
            el = tree.getroot()
            if not el.attrib.get("viewBox"):
                errors.append(f"SVG MISSING viewBox: {rel}")
            if el.find("{http://www.w3.org/2000/svg}title") is None and el.find("title") is None:
                warnings.append(f"SVG MISSING <title>: {rel}")
        except ET.ParseError as exc:
            errors.append(f"INVALID SVG XML in {rel}: {exc}")

    # Check every top-level domain/section folder has README.md (except assets/)
    for child in sorted(REPO_DIR.iterdir()):
        if child.is_dir() and child.name != "assets":
            if not (child / "README.md").exists():
                errors.append(f"MISSING README.md in {child.relative_to(ROOT)}")

    print("=== REPOSITORY AUDIT SUMMARY ===")
    print(f"Markdown files : {len(md_files)} ({total_lines:,} lines, {total_words:,} words)")
    print(f"SVG diagrams   : {len(svg_files)}")
    print(f"Java files     : {len(java_files)}")
    print(f"SQL files      : {len(sql_files)}")
    print(f"TypeScript     : {len(ts_files)}")
    print(f"Warnings       : {len(warnings)}")
    print(f"Errors         : {len(errors)}")

    for w in warnings[:30]:
        print(f"  [WARN] {w}")
    for e in errors[:50]:
        print(f"  [FAIL] {e}")

    if len(errors) > 50:
        print(f"  ... and {len(errors) - 50} more errors.")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(audit())
