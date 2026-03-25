<#
.SYNOPSIS
    Move files from a source folder to a destination, with optional filtering.

.DESCRIPTION
    Moves files matching a filter from source to destination.
    Optionally creates dated subfolders and logs actions.

.PARAMETER SourcePath
    Folder to move files FROM.

.PARAMETER DestPath
    Folder to move files TO.

.PARAMETER Filter
    File filter pattern (default: *.*)

.PARAMETER DatedSubfolder
    If set, create a YYYY-MM subfolder inside DestPath.

.PARAMETER DryRun
    Preview moves without actually moving files.

.EXAMPLE
    .\move_files.ps1 -SourcePath "C:\Input" -DestPath "C:\Output" -Filter "*.xlsx" -DatedSubfolder
#>

param(
    [Parameter(Mandatory=$true)]  [string]$SourcePath,
    [Parameter(Mandatory=$true)]  [string]$DestPath,
    [string]$Filter = "*.*",
    [switch]$DatedSubfolder,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

# Build destination
$dest = $DestPath
if ($DatedSubfolder) {
    $dest = Join-Path $DestPath (Get-Date -Format "yyyy-MM")
}

if (-not (Test-Path $SourcePath)) {
    Write-Error "Source path not found: $SourcePath"
    exit 1
}

$files = Get-ChildItem -Path $SourcePath -Filter $Filter -File
$count = 0

foreach ($file in $files) {
    $target = Join-Path $dest $file.Name
    if ($DryRun) {
        Write-Host "[DRY RUN] Would move: $($file.FullName) -> $target"
    } else {
        if (-not (Test-Path $dest)) { New-Item -ItemType Directory -Path $dest | Out-Null }
        Move-Item -Path $file.FullName -Destination $target
        Write-Host "Moved: $($file.Name)"
    }
    $count++
}

Write-Host "`nDone. $count file(s) $(if ($DryRun) {'would be moved'} else {'moved'}) to $dest"
