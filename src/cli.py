"""CLI: python -m src.cli generate --input portfolio.yaml --output docs --theme dark"""
import argparse
from src.generator import generate

def main():
    p = argparse.ArgumentParser(prog="portfolio-engine")
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--input", default="portfolio.yaml")
    g.add_argument("--output", default="docs")
    g.add_argument("--theme", choices=["light", "dark"], default="light")
    args = p.parse_args()
    if args.cmd == "generate":
        out = generate(args.input, args.output, args.theme)
        print(f"Generated {out}")

if __name__ == "__main__":
    main()
