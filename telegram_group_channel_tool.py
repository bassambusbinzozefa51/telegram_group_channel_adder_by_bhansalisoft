#!/usr/bin/env python3
"""
Dummy starter for BhansaliSoft Telegram Group and Channel Adder Software.

This placeholder accepts configuration parameters and writes a JSON summary.
It does not connect to Telegram, scrape groups or members, add users to groups,
rotate accounts, or send messages. No public API specification was supplied.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def build_result(args):
    return {
        "success": False,
        "mode": "dummy",
        "message": (
            "Placeholder only. No Telegram connection, scraping, account "
            "rotation, or member-management operation was performed."
        ),
        "parameters": {
            "operation": args.operation,
            "chat": args.chat,
            "account_label": args.account_label,
            "limit": args.limit,
            "delay": args.delay,
            "output_format": args.output_format,
        },
        "created_at": datetime.now(timezone.utc).isoformat(),
        "total_records": 0,
        "data": [],
    }


def main():
    parser = argparse.ArgumentParser(
        description="Dummy Python starter for Telegram group/channel workflows."
    )
    parser.add_argument(
        "--operation",
        choices=["groups", "members", "channels", "add-members"],
        default="groups",
        help="Placeholder operation label; no Telegram action is executed.",
    )
    parser.add_argument("--chat", default="", help="Group/channel reference recorded in JSON.")
    parser.add_argument("--account-label", default="", help="Local account label only; no login occurs.")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--delay", type=float, default=1.0)
    parser.add_argument("--output-format", choices=["json", "excel"], default="json")
    parser.add_argument("--output", default="output/result.json")
    args = parser.parse_args()

    if args.limit < 0:
        parser.error("--limit cannot be negative.")
    if args.delay < 0:
        parser.error("--delay cannot be negative.")

    result = build_result(args)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Dummy JSON result saved to: {output_path.resolve()}")
    print("No Telegram API calls or member-management actions were performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
