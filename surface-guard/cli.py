
#!/usr/bin/env python3
"""
backend-surface-scanner v0.1
Defensive, non-intrusive backend & API surface scanner.
"""
import argparse
from engine.analyzer import Analyzer

def main():
    p = argparse.ArgumentParser(description="Defensive backend & API surface scanner")
    sub = p.add_subparsers(dest="cmd", required=True)
    scan = sub.add_parser("scan", help="Run scan")
    scan.add_argument("target")
    scan.add_argument("--http", action="store_true")
    scan.add_argument("--tcp", action="store_true")
    scan.add_argument("--ssh", action="store_true")
    scan.add_argument("--openapi")
    scan.add_argument("--format", choices=["json","html"], default="json")
    scan.add_argument("--output", default="report.json")
    args = p.parse_args()

    a = Analyzer(args.target, openapi_path=args.openapi)
    a.run(http=args.http, tcp=args.tcp, ssh=args.ssh)
    a.export(args.output, args.format)

if __name__ == "__main__":
    main()
