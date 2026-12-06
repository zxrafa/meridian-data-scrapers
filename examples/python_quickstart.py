"""Clean Python client showcase for Meridian Data Apify Actors."""

from __future__ import annotations

import argparse
import csv
import json
import os
from pathlib import Path
from typing import Any

from apify_client import ApifyClient

ACTOR_PRESETS: dict[str, tuple[str, dict[str, Any]]] = {
    "new-saas-ai-launches-radar": (
        "meridian-data/new-saas-ai-launches-radar",
        {
            "platforms": ["peerlist", "uneed", "microlaunch", "betalist"],
            "onlyNew": True,
            "monitorStateName": "daily-saas-launches",
            "maxItems": 20,
        },
    ),
    "ai-tech-startup-jobs-monitor": (
        "meridian-data/ai-tech-startup-jobs-monitor",
        {
            "sources": ["ai_jobs", "hiring_cafe", "echojobs", "wttj"],
            "remoteOnly": True,
            "searchQuery": "AI",
            "onlyNew": True,
            "maxItems": 25,
        },
    ),
    "newsletter-sponsorship-marketplace-scraper": (
        "meridian-data/newsletter-sponsorship-marketplace-scraper",
        {
            "sources": ["paved", "hecto", "inboxreads"],
            "minSubscribers": 10000,
            "maxCpmUsd": 40,
            "maxItems": 20,
        },
    ),
    "ai-automation-partners-scraper": (
        "meridian-data/ai-automation-partners-scraper",
        {"platforms": ["zapier", "make", "n8n"], "maxItems": 20},
    ),
    "nocode-web-app-agencies-scraper": (
        "meridian-data/nocode-web-app-agencies-scraper",
        {"platforms": ["framer", "bubble", "flutterflow", "glide"], "maxItems": 20},
    ),
    "brazil-franchises-abf-scraper": (
        "meridian-data/brazil-franchises-abf-scraper",
        {"mode": "segment", "segment": "alimentacao", "fetchDetails": True, "maxItems": 10},
    ),
}


def run_actor(token: str, actor_key: str) -> list[dict[str, Any]]:
    """Run one Meridian Data Actor synchronously and return dataset items."""
    actor_id, run_input = ACTOR_PRESETS[actor_key]
    client = ApifyClient(token)
    run = client.actor(actor_id).call(run_input=run_input)
    dataset_id = run["defaultDatasetId"]
    return list(client.dataset(dataset_id).iterate_items())


def export_items(items: list[dict[str, Any]], fmt: str, output_path: Path) -> None:
    """Write extracted records to JSON or flattened CSV (UTF-8)."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        return

    keys = sorted({k for row in items for k in row.keys()})
    with output_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=keys)
        writer.writeheader()
        for row in items:
            flat = {
                k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v
                for k, v in row.items()
            }
            writer.writerow(flat)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run any Meridian Data Apify Actor via Python.")
    parser.add_argument("--actor", choices=sorted(ACTOR_PRESETS), default="new-saas-ai-launches-radar")
    parser.add_argument("--format", choices=["json", "csv"], default="json")
    parser.add_argument("--output", default="output.json", help="Output file path")
    args = parser.parse_args()

    token = os.getenv("APIFY_TOKEN", "YOUR_APIFY_TOKEN")
    if token == "YOUR_APIFY_TOKEN":
        raise SystemExit("Set APIFY_TOKEN environment variable before running (replace YOUR_APIFY_TOKEN).")

    items = run_actor(token, args.actor)
    export_items(items, args.format, Path(args.output))
    print(f"Exported {len(items)} records from meridian-data/{args.actor} to {args.output}")


if __name__ == "__main__":
    main()
