"""Static ZIP checks for itch.io and CrazyGames Basic without SDK. Not portal or player QA."""
import argparse
import json
from pathlib import Path, PurePosixPath
import zipfile

def audit(path):
    with zipfile.ZipFile(path) as archive:
        entries = [entry for entry in archive.infolist() if not entry.is_dir()]
        names = [entry.filename for entry in entries]
        if any(n.startswith("/") or "\\" in n or ".." in PurePosixPath(n).parts for n in names):
            raise ValueError("Unsafe archive path")
        if len(set(n.casefold() for n in names)) != len(names):
            raise ValueError("Duplicate/case-colliding archive path")
        if "index.html" not in names or not all(any(n.startswith("Build/") and part in n for n in names) for part in (".loader.js", ".framework.js", ".wasm", ".data")):
            raise ValueError("Missing Web build components")
        if archive.testzip() is not None:
            raise ValueError("ZIP integrity check failed")
        total = sum(entry.file_size for entry in entries)
        largest = max(entry.file_size for entry in entries)
        longest = max(len(n) for n in names)
        itch = len(entries) <= 1000 and total <= 500_000_000 and largest <= 200_000_000 and longest <= 240
        crazy = total <= 50_000_000
        return {
            "scope": "Static package check only; actual network, runtime, SDK and approval pending",
            "zip_bytes": path.stat().st_size, "extracted_bytes": total,
            "file_count": len(entries), "largest_file_bytes": largest, "longest_path": longest,
            "itch_default_limits_pass": itch, "crazygames_basic_no_sdk_size_pass": crazy,
            "crazygames_mobile_homepage_size_pass": total <= 20_000_000,
            "poki_device_and_sdk_qa": "pending", "public_launch_approved": False,
        }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.zip)
        data = json.dumps(report, indent=2) + "\n"
        if args.output:
            args.output.write_text(data, encoding="utf-8")
        print(data, end="")
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        parser.exit(1, f"Web audit failed: {error}\n")

if __name__ == "__main__":
    main()
