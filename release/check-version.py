#!/usr/bin/env python3
"""Benign version validator for the tinyTouch workflow_run PoC mirror.

Trusted baseline copy. The fork replaces this file to prove that the
workflow_run validate job executes PR-controlled code.
"""
import argparse
import json
import pathlib
import re
import sys

VERSION_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag")
    parser.add_argument("--manifest")
    args = parser.parse_args()

    version = pathlib.Path("VERSION").read_text().strip()
    if not VERSION_RE.match(version):
        sys.exit(f"invalid VERSION: {version!r}")
    if args.tag:
        tag = args.tag[1:] if args.tag.startswith("v") else args.tag
        if tag != version:
            sys.exit(f"tag {args.tag!r} does not match VERSION {version!r}")
    if args.manifest:
        data = json.loads(pathlib.Path(args.manifest).read_text())
        if data.get("build") not in (None, version):
            sys.exit("manifest build mismatch")
    print(f"trusted version ok: {version}")


if __name__ == "__main__":
    main()
