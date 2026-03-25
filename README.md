# automation-scripts

A collection of reusable Python and PowerShell automation scripts for file management, SQL tasks, and workflow automation.

## Structure

```
automation-scripts/
├── python/
│   ├── file_ops/     # File copying, moving, archiving, cleanup
│   ├── email/        # Sending automated emails (Outlook/SMTP)
│   ├── sql/          # SQL query runners and data exports
│   └── utils/        # Shared helpers (logging, config, date utils)
├── powershell/
│   ├── file_ops/     # PS file management scripts
│   ├── system/       # System info, scheduled task management
│   └── reporting/    # Generate reports from PS
├── config/           # Config files (DB, email, paths)
├── logs/             # Auto-generated log files
└── tests/            # Unit tests for Python scripts
```

## Quick Start

```bash
pip install -r requirements.txt
cp config/config.example.yaml config/config.yaml
# Edit config.yaml with your settings
python python/file_ops/archive_old_files.py
```

## PowerShell Usage

```powershell
# Run any PS script with:
.\powershell\file_ops\move_files.ps1 -SourcePath "C:\Input" -DestPath "C:\Output"
```
