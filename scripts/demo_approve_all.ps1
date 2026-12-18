# Demo shortcut for the human gate: approve every Pending test case in the demo database.
# In real use a person reads and approves each case; this only saves time on camera.
#   .\scripts\demo_approve_all.ps1                      (uses reports/demo/steps.db)
#   .\scripts\demo_approve_all.ps1 -Db other.db
param([string]$Db = "reports/demo/steps.db")

$root = Split-Path $PSScriptRoot -Parent
Set-Location $root
$ids = python -m aitaf review --db $Db --list | ForEach-Object { ($_ -split '\s+')[0] } | Where-Object { $_ -like 'TC-*' }
if (-not $ids) { Write-Host "FAIL: no test cases found in $Db. Run 'aitaf generate' first."; exit 1 }
foreach ($id in $ids) { python -m aitaf review --db $Db --approve $id 2>$null | Out-Null }
$total = @($ids).Count
$approved = @(python -m aitaf review --db $Db --list | Where-Object { $_ -match "Approved" }).Count
Write-Host "$approved of $total test cases approved"
if ($approved -ne $total) { exit 1 }
