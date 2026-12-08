#!/usr/bin/env python3
"""Verify or replay selected edits in an extracted OpenClaw 2026.9.5 tarball."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path


def main():
    manifest = json.loads(Path(__file__).with_name("patches.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="Path to the extracted package directory")
    parser.add_argument("patches", nargs="+", choices=manifest["patches"])
    parser.add_argument("--apply", action="store_true", help="Write patches to the staged package")
    args = parser.parse_args()

    version = json.loads((args.package / "package.json").read_text())
    if (version["name"], version["version"]) != ("openclaw", manifest["version"]):
        raise SystemExit("Package name or version does not match the patch set")

    edits_by_file = defaultdict(list)
    for patch in dict.fromkeys(args.patches):
        for edit in manifest["patches"][patch]:
            edits_by_file[edit["file"]].append(edit)

    outputs = {}
    for relative_path, edits in edits_by_file.items():
        path = args.package / relative_path
        content = path.read_bytes()
        if sha256(content).hexdigest() != edits[0]["before_sha256"]:
            raise SystemExit(f"{relative_path}: unexpected upstream SHA-256")
        for edit in edits:
            old = edit["old"].encode()
            if content.count(old) != 1:
                raise SystemExit(f"{relative_path}: expected exactly one matching fragment")
            content = content.replace(old, edit["new"].encode())
        expected = edits[0]["after_sha256"] if len(edits) == 1 else manifest["combined_worker_sha256"]
        if sha256(content).hexdigest() != expected:
            raise SystemExit(f"{relative_path}: unexpected patched SHA-256")
        outputs[path] = content

    for path, content in outputs.items():
        if args.apply:
            path.write_bytes(content)
        print(f"{'Patched' if args.apply else 'Verified'} {path.relative_to(args.package)}")


if __name__ == "__main__":
    main()
