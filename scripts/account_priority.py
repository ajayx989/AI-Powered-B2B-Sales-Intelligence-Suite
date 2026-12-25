#!/usr/bin/env python3
"""Evidence-aware account prioritization for an illustrative FMCG ICP.

Reads a JSON list of account records; outputs a ranked, spreadsheet-ready CSV.
Scores are policy-based research priorities, not conversion probabilities.
"""
import argparse
import csv
import json
from pathlib import Path

WEIGHTS = {
    "industry_fit": 30,
    "distribution_complexity": 25,
    "field_sales_need": 20,
    "digital_initiative": 15,
    "buyer_role_identified": 10,
}
STATES = {"supported", "contradicted", "unknown"}


def score_account(account):
    if not isinstance(account, dict):
        raise ValueError("Account must be an object")
    name = account.get("account")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Account name is required")
    signals = account.get("signals", {})
    if not isinstance(signals, dict) or set(signals) - set(WEIGHTS):
        raise ValueError("Signals must be an object containing known criteria")
    confirmed = assessed = 0
    for field, weight in WEIGHTS.items():
        signal = signals.get(field, {"status": "unknown"})
        if not isinstance(signal, dict) or signal.get("status") not in STATES:
            raise ValueError(f"{field}: invalid status")
        status = signal["status"]
        evidence = signal.get("evidence", "")
        if status != "unknown":
            if not isinstance(evidence, str) or not evidence.strip():
                raise ValueError(f"{field}: evidence required for {status}")
            assessed += weight
        if status == "supported":
            confirmed += weight
    possible = confirmed + 100 - assessed
    industry = signals.get("industry_fit", {}).get("status", "unknown")
    if industry == "contradicted":
        priority = "Out of ICP"
    elif assessed < 75 or industry != "supported":
        priority = "Research required"
    elif confirmed >= 75:
        priority = "High"
    elif confirmed >= 50:
        priority = "Medium"
    else:
        priority = "Low"
    return {
        "account": name.strip(),
        "score_min": confirmed,
        "score_max": possible,
        "evidence_coverage_pct": assessed,
        "priority": priority,
    }


def rank_accounts(accounts):
    if not isinstance(accounts, list):
        raise ValueError("Expected a JSON list of accounts")
    records = [score_account(account) for account in accounts]
    order = {"High": 0, "Medium": 1, "Research required": 2, "Low": 3, "Out of ICP": 4}
    return sorted(records, key=lambda x: (order[x["priority"]], -x["score_min"], -x["evidence_coverage_pct"], x["account"]))


def write_csv(records, path):
    cols = ["account", "score_min", "score_max", "evidence_coverage_pct", "priority"]
    with Path(path).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        for record in records:
            row = dict(record)
            # Prevent spreadsheet formula interpretation of untrusted account names.
            if row["account"].lstrip().startswith(("=", "+", "-", "@")):
                row["account"] = "'" + row["account"]
            writer.writerow(row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON account records")
    parser.add_argument("--output", type=Path, required=True, help="CSV output file")
    args = parser.parse_args()
    try:
        accounts = json.loads(args.input.read_text(encoding="utf-8"))
        records = rank_accounts(accounts)
        write_csv(records, args.output)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(f"Wrote {len(records)} accounts to {args.output}")


if __name__ == "__main__":
    main()
