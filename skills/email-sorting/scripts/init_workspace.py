#!/usr/bin/env python3
"""Create a new private local workspace. Does not read or change any mailbox."""
import argparse
import json
import os
from pathlib import Path
import sys


def initialize(path, provider):
    if provider not in {"gmail", "microsoft", "other"}:
        raise ValueError("provider must be gmail, microsoft or other")
    root = Path(path).expanduser().resolve()
    skill = Path(__file__).resolve().parents[1]
    if root == skill or skill in root.parents:
        raise ValueError("workspace must be outside the installed skill")
    if any((parent / ".git").exists() for parent in (root, *root.parents)):
        raise ValueError("workspace must be outside Git repositories")
    if root.exists():
        raise ValueError("workspace already exists; choose a new path or use the existing profile")
    template = json.loads((skill / "assets/profile.template.json").read_text(encoding="utf-8"))
    template["provider"] = provider
    root.mkdir(parents=True, mode=0o700)
    # Exact permissions are available on POSIX; Windows uses the user's directory ACLs.
    if os.name == "posix":
        root.chmod(0o700)
    for name, text in {
        "profile.json": json.dumps(template, indent=2) + "\n",
        ".gitignore": "*\n",
        "feedback.md": "# Sorting feedback\n\nRecord the member's corrections here.\n",
    }.items():
        fd = os.open(root / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
    for name in ("proposals", "receipts"):
        (root / name).mkdir(mode=0o700)
    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", required=True, help="New member-owned private directory")
    parser.add_argument("--provider", choices=["gmail", "microsoft", "other"], required=True)
    args = parser.parse_args()
    try:
        root = initialize(args.path, args.provider)
    except (OSError, ValueError) as error:
        print(f"Not initialized: {error}", file=sys.stderr)
        return 1
    print(f"Private draft workspace created: {root}")
    print("No mailbox was connected, read or changed. Begin the read-only consultation next.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
