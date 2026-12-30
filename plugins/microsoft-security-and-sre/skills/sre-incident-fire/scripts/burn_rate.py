#!/usr/bin/env python3
"""Multi-window SLO burn-rate alert threshold calculator (Google SRE Workbook pattern)."""
from __future__ import annotations

import argparse


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute multi-window SLO burn-rate alert thresholds.")
    parser.add_argument("--slo", type=float, default=99.9, help="SLO target percentage (e.g. 99.9)")
    parser.add_argument("--window-days", type=int, default=30, help="Error budget window in days")
    args = parser.parse_args()

    budget_fraction = (100.0 - args.slo) / 100.0
    total_minutes = args.window_days * 24 * 60
    budget_minutes = total_minutes * budget_fraction
    print(f"SLO: {args.slo:.3f}% over {args.window_days}d | Error Budget: {budget_minutes:.1f} min ({budget_fraction*100:.3f}%)")
    print("Suggested Multi-Window Alerts:")
    for label, burn, long_w, short_w, pct_consumed in [
        ("PAGE (2% in 1h)", 14.4, "1h", "5m", 2.0),
        ("PAGE (5% in 6h)", 6.0, "6h", "30m", 5.0),
        ("TICKET (10% in 3d)", 1.0, "3d", "6h", 10.0),
    ]:
        print(f"  - {label:20s}: burn_rate > {burn:4.1f}x (error_rate > {budget_fraction*burn*100:.4f}%) | windows: {long_w} & {short_w} | consumes ~{pct_consumed:.0f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
