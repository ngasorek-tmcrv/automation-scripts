"""
archive_old_files.py
Move files older than N days from a source folder into a dated archive folder.

Usage:
    python archive_old_files.py --source "C:/Reports" --dest "C:/Archive" --days 30
"""

import os
import shutil
import argparse
from pathlib import Path
from datetime import datetime, timedelta


def archive_old_files(source_dir: str, dest_dir: str, days_old: int = 30, dry_run: bool = False):
    source = Path(source_dir)
    dest = Path(dest_dir)
    cutoff = datetime.now() - timedelta(days=days_old)
    archive_folder = dest / datetime.now().strftime("%Y-%m")
    moved = 0

    if not source.exists():
        print(f"Source folder not found: {source}")
        return

    for file in source.iterdir():
        if not file.is_file():
            continue
        mod_time = datetime.fromtimestamp(file.stat().st_mtime)
        if mod_time < cutoff:
            if not dry_run:
                archive_folder.mkdir(parents=True, exist_ok=True)
                shutil.move(str(file), archive_folder / file.name)
            print(f"{'[DRY RUN] ' if dry_run else ''}Archived: {file.name} (modified {mod_time.date()})")
            moved += 1

    print(f"\nDone. {moved} file(s) {'would be ' if dry_run else ''}archived to {archive_folder}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Archive files older than N days")
    parser.add_argument("--source", required=True, help="Source folder path")
    parser.add_argument("--dest", required=True, help="Archive destination folder")
    parser.add_argument("--days", type=int, default=30, help="Age threshold in days (default: 30)")
    parser.add_argument("--dry-run", action="store_true", help="Preview without moving files")
    args = parser.parse_args()

    archive_old_files(args.source, args.dest, args.days, args.dry_run)
