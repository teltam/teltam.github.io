#!/usr/bin/env python3
"""Generate index.md from markdown files in md/ directory."""

import subprocess
from datetime import date
from pathlib import Path

MD_DIR = Path("md")
INDEX_FILE = Path("index.md")


def extract_title(filepath):
    """Extract title from second line of file."""
    with open(filepath, 'r') as f:
        lines = f.readlines()
    if len(lines) < 2:
        return filepath.stem
    return lines[1].split(':')[1].strip().strip("'").strip()


def creation_date(filepath):
    """Use the author's local date when the post was added, even across renames."""
    added = subprocess.check_output(
        ["git", "log", "-1", "--follow", "--diff-filter=A", "--format=%as", "--", filepath],
        text=True,
    ).strip()
    if added:
        return date.fromisoformat(added)

    # Preview uncommitted drafts on filesystems with or without birth times.
    stat = filepath.stat()
    return date.fromtimestamp(getattr(stat, "st_birthtime", stat.st_mtime))


def generate_index():
    """Generate index.md with list of posts."""
    posts = []

    for md_file in sorted(MD_DIR.glob("*.md")):
        title = extract_title(md_file)
        published = creation_date(md_file)
        html_file = f"posts/{md_file.stem}.html"
        posts.append((published, title, html_file))

    # Sort by date, newest first
    posts.sort(key=lambda x: x[0], reverse=True)

    lines = [
        "---",
        "title: Hello world!",
        "---",
        "",
        "## Posts",
        "",
    ]

    for published, title, html_file in posts:
        date_str = published.strftime("%b %d, %Y")
        lines.append(f"- [{title} ({date_str})]({html_file})")

    lines.append("")
    INDEX_FILE.write_text("\n".join(lines))


if __name__ == "__main__":
    generate_index()
