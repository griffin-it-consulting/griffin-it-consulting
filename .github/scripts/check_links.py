"""Check that every relative link, image and heading anchor in the Markdown files exists."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = "https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/"
LINK = re.compile(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"')


def anchors(path):
    found = set()
    for title in re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M):
        found.add(re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-"))
    return found


def main():
    errors, checked = [], 0
    for page in sorted(ROOT.rglob("*.md")):
        for match in LINK.finditer(page.read_text(encoding="utf-8")):
            link = match[1] or match[2]
            base = page.parent
            if link.startswith(RAW):
                link, base = link[len(RAW):], ROOT
            if link.startswith(("http://", "https://", "mailto:")):
                continue
            checked += 1
            name, _, anchor = link.partition("#")
            target = (base / name).resolve() if name else page
            if not target.exists() or (anchor and target.suffix == ".md" and anchor not in anchors(target)):
                errors.append(f"{page.relative_to(ROOT)}: {link}")
    print("\n".join(errors) or f"{checked} links OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
