#!/usr/bin/env python3
"""
US Federal Grants (Grants.gov) & FDA Recall Compliance Radar — Open-Source Lite CLI (Zero Deps)
Live free web terminal: https://stylefuse.top/grants/
Full commercial kit + x402 API: https://stylefuse.top/store/
"""
from __future__ import annotations

import argparse
import json
import ssl
import urllib.request

CTX = ssl.create_default_context()
UA = "QuantEdgeLabs-OpenSource/1.0 (+https://stylefuse.top/grants/)"


def search_grants(keyword: str = "", agency: str = "", rows: int = 10) -> dict:
    payload = {"rows": max(1, min(30, rows)), "oppStatuses": "posted"}
    if keyword:
        payload["keyword"] = keyword
    if agency:
        payload["agencies"] = agency.upper()
    req = urllib.request.Request(
        "https://api.grants.gov/v1/api/search2",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": UA},
        method="POST",
    )
    with urllib.request.urlopen(req, context=CTX, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8")).get("data", {})
    return {
        "total_matched": data.get("hitCount", 0),
        "grants": [
            {
                "id": str(h.get("id", "")),
                "number": h.get("number", ""),
                "title": h.get("title", ""),
                "agency": h.get("agencyCode", ""),
                "close_date": h.get("closeDate", ""),
                "url": f"https://www.grants.gov/search-results-detail/{h.get('id', '')}",
            }
            for h in (data.get("oppHits") or [])
        ],
    }


def search_fda(category: str = "food", limit: int = 10) -> dict:
    url = f"https://api.fda.gov/{category}/enforcement.json?limit={max(1, min(30, limit))}&sort=report_date:desc"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), context=CTX, timeout=15) as r:
        items = json.loads(r.read().decode("utf-8")).get("results", [])
    return {
        "category": category,
        "recalls": [
            {
                "classification": x.get("classification", ""),
                "firm": x.get("recalling_firm", ""),
                "state": x.get("state", ""),
                "report_date": x.get("report_date", ""),
                "reason": (x.get("reason_for_recall") or "")[:200],
            }
            for x in items
        ],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Live US Federal Grants (Grants.gov) & FDA Recalls (openFDA) CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("grants")
    g.add_argument("--keyword", default="")
    g.add_argument("--agency", default="")
    g.add_argument("--rows", type=int, default=10)
    f = sub.add_parser("fda")
    f.add_argument("--category", choices=["food", "drug", "device"], default="food")
    f.add_argument("--limit", type=int, default=10)
    args = ap.parse_args()
    res = search_grants(args.keyword, args.agency, args.rows) if args.cmd == "grants" else search_fda(args.category, args.limit)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
