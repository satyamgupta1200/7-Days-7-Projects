"""Starter CLI entry point."""

import argparse


def main() -> int:
    parser = argparse.ArgumentParser(description="Project CLI")
    parser.add_argument("--ping", action="store_true", help="Quick health check")
    args = parser.parse_args()
    if args.ping:
        print("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
