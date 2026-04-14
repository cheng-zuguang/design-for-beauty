#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import re
import shutil
from collections import defaultdict
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE_ROOT = (REPO_ROOT.parent / "awesome-design-md").resolve()
ENTRY_RE = re.compile(
    r"- \[\*\*(?P<brand>.+?)\*\*\]\((?P<url>https://github\.com/VoltAgent/awesome-design-md/tree/main/design-md/(?P<slug>.+?)/)\) - (?P<summary>.+)"
)
OVERRIDES = {
    "tencent-cloud": {
        "brand": "Tencent Cloud",
        "category": "Tencent",
        "summary": "Cloud platform. Blue-led enterprise marketing with luminous AI-era gradients.",
    },
    "wecom": {
        "brand": "WeCom",
        "category": "Tencent",
        "summary": "Enterprise collaboration product. Airy blue-white trust aesthetic with soft atmospheric gradients.",
    },
}


@dataclass
class Entry:
    slug: str
    brand: str
    category: str
    summary: str
    local_path: str
    source_path: str
    source_url: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Vendor DESIGN.md references from awesome-design-md and rebuild the local catalog."
    )
    parser.add_argument(
        "--source-root",
        type=Path,
        default=DEFAULT_SOURCE_ROOT,
        help="Path to the awesome-design-md repository root.",
    )
    parser.add_argument(
        "--dest-root",
        type=Path,
        default=REPO_ROOT,
        help="Path to this skill repository.",
    )
    return parser.parse_args()


def parse_readme_metadata(readme_path: Path) -> tuple[dict[str, dict[str, str]], list[str]]:
    metadata: dict[str, dict[str, str]] = {}
    category_order: list[str] = []
    current_category: str | None = None

    for raw_line in readme_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("### "):
            current_category = line[4:].strip()
            category_order.append(current_category)
            continue
        match = ENTRY_RE.match(line)
        if match and current_category:
            slug = match.group("slug")
            metadata[slug] = {
                "brand": match.group("brand"),
                "category": current_category,
                "summary": match.group("summary").strip(),
                "source_url": match.group("url"),
            }

    return metadata, category_order


def fallback_brand_name(slug: str) -> str:
    normalized = slug.replace(".app", "").replace(".ai", "")
    return normalized.replace("-", " ").replace(".", " ").title()


def collect_entries(source_root: Path, dest_root: Path) -> tuple[list[Entry], list[str]]:
    metadata, category_order = parse_readme_metadata(source_root / "README.md")
    source_design_root = source_root / "design-md"
    dest_design_root = dest_root / "references" / "design-md"

    if dest_design_root.exists():
        shutil.rmtree(dest_design_root)
    dest_design_root.mkdir(parents=True, exist_ok=True)

    entries: list[Entry] = []
    for design_path in sorted(source_design_root.glob("*/DESIGN.md")):
        slug = design_path.parent.name
        dest_path = dest_design_root / slug / "DESIGN.md"
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(design_path, dest_path)

        meta = metadata.get(slug, {})
        override = OVERRIDES.get(slug, {})
        entries.append(
            Entry(
                slug=slug,
                brand=override.get("brand", meta.get("brand", fallback_brand_name(slug))),
                category=override.get("category", meta.get("category", "Uncategorized")),
                summary=override.get("summary", meta.get("summary", "No summary available.")),
                local_path=str(dest_path.relative_to(dest_root)),
                source_path=str(design_path),
                source_url=meta.get(
                    "source_url",
                    f"https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/{slug}/",
                ),
            )
        )

    known_categories = {entry.category for entry in entries}
    ordered_categories = [category for category in category_order if category in known_categories]
    for category in sorted(known_categories - set(ordered_categories)):
        ordered_categories.append(category)

    return entries, ordered_categories


def write_catalog_json(entries: list[Entry], dest_root: Path) -> None:
    payload = {
        "generated_on": date.today().isoformat(),
        "source_repository": "https://github.com/VoltAgent/awesome-design-md",
        "source_directory": "design-md",
        "count": len(entries),
        "entries": [asdict(entry) for entry in entries],
    }
    output_path = dest_root / "references" / "catalog.json"
    output_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def escape_table_cell(value: str) -> str:
    return value.replace("|", "\\|")


def write_catalog_md(entries: list[Entry], categories: list[str], dest_root: Path, source_root: Path) -> None:
    grouped: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        grouped[entry.category].append(entry)

    lines: list[str] = [
        "# Design Catalog",
        "",
        "Start here before loading any full reference file.",
        "",
        f"- Generated on: {date.today().isoformat()}",
        f"- Total DESIGN.md references: {len(entries)}",
        f"- Source repository: [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)",
        f"- Source snapshot path: `{source_root}`",
        "",
        "## How to use this catalog",
        "",
        "- Read this file first, then open only the 1-3 most relevant `references/design-md/<slug>/DESIGN.md` files.",
        "- Use brand names when the user asks for a specific look (`Stripe`, `Apple`, `Linear`, `Notion`, etc.).",
        "- Use summaries and categories when the user describes a mood instead of a brand (`editorial`, `cinematic`, `developer-first`, `premium minimal`, `dashboard-heavy`).",
        "- Prefer one primary reference; add a second only when you need a separate color or interaction influence.",
        "",
        "## Search tips",
        "",
        "```bash",
        "rg -n \"monochrome|gradient|editorial|premium|dashboard|developer|playful\" references/catalog.md",
        "```",
        "",
        "## Categories",
        "",
    ]

    for category in categories:
        lines.append(f"### {category}")
        lines.append("")
        lines.append("| Brand | Slug | Summary | Local Reference | Upstream |")
        lines.append("| --- | --- | --- | --- | --- |")
        for entry in sorted(grouped[category], key=lambda item: item.brand.lower()):
            lines.append(
                "| {brand} | `{slug}` | {summary} | `{local_path}` | [source]({source_url}) |".format(
                    brand=escape_table_cell(entry.brand),
                    slug=entry.slug,
                    summary=escape_table_cell(entry.summary),
                    local_path=entry.local_path,
                    source_url=entry.source_url,
                )
            )
        lines.append("")

    output_path = dest_root / "references" / "catalog.md"
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    args = parse_args()
    source_root = args.source_root.resolve()
    dest_root = args.dest_root.resolve()

    readme_path = source_root / "README.md"
    source_design_root = source_root / "design-md"
    if not readme_path.exists() or not source_design_root.exists():
        raise SystemExit(
            f"Source root must contain README.md and design-md/: {source_root}"
        )

    entries, categories = collect_entries(source_root, dest_root)
    write_catalog_json(entries, dest_root)
    write_catalog_md(entries, categories, dest_root, source_root)

    print(f"Synced {len(entries)} DESIGN.md files from {source_root}")


if __name__ == "__main__":
    main()
