"""
bulk_rename.py
Bulk rename files in a folder using a pattern (prefix, suffix, date stamp, find-replace).

Usage:
    python bulk_rename.py --folder "C:/Reports" --prefix "TMC_" --datestamp
    python bulk_rename.py --folder "C:/Reports" --find "Report" --replace "Summary"
"""

import argparse
from pathlib import Path
from datetime import datetime


def bulk_rename(
    folder: str,
    prefix: str = "",
    suffix: str = "",
    find: str = "",
    replace: str = "",
    datestamp: bool = False,
    dry_run: bool = False,
    extensions: list = None,
):
    folder_path = Path(folder)
    date_str = datetime.now().strftime("%Y%m%d") if datestamp else ""
    renamed = 0

    for file in sorted(folder_path.iterdir()):
        if not file.is_file():
            continue
        if extensions and file.suffix.lower() not in extensions:
            continue

        stem = file.stem
        if find:
            stem = stem.replace(find, replace)

        new_name = f"{prefix}{date_str}{'_' if date_str and prefix else ''}{stem}{suffix}{file.suffix}"
        new_path = file.parent / new_name

        if new_path == file:
            continue

        print(f"{'[DRY RUN] ' if dry_run else ''}{file.name}  →  {new_name}")
        if not dry_run:
            file.rename(new_path)
        renamed += 1

    print(f"\nDone. {renamed} file(s) {'would be ' if dry_run else ''}renamed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Bulk rename files")
    parser.add_argument("--folder", required=True)
    parser.add_argument("--prefix", default="")
    parser.add_argument("--suffix", default="")
    parser.add_argument("--find", default="")
    parser.add_argument("--replace", default="")
    parser.add_argument("--datestamp", action="store_true", help="Prepend today's date")
    parser.add_argument("--ext", nargs="+", help="Filter by extension, e.g. .xlsx .pdf")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    bulk_rename(
        args.folder, args.prefix, args.suffix,
        args.find, args.replace, args.datestamp,
        args.dry_run, args.ext,
    )
