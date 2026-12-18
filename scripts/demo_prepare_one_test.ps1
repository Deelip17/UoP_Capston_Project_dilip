# Prepare step D6 of the video: a folder that holds only ONE script (the add-to-cart test),
# so it can be shown slowly in a visible browser. Run it after step D5, off camera.
# It creates reports\demo\one and nothing else.
$root = Split-Path $PSScriptRoot -Parent
$src = Join-Path $root "reports\demo\before\scripts"
$dst = Join-Path $root "reports\demo\one"
if (-not (Test-Path $src)) { Write-Host "FAIL: run step D5 first (reports\demo\before\scripts is missing)"; exit 1 }
if (Test-Path $dst) { Remove-Item -Recurse -Force $dst }
Copy-Item $src $dst -Recurse
Get-ChildItem (Join-Path $dst "tests") -Filter "test_*.py" |
    Where-Object { $_.Name -ne "test_tc_5372a273_01.py" } | Remove-Item
$left = @(Get-ChildItem (Join-Path $dst "tests") -Filter "test_*.py").Count
Write-Host "ready: $left script in reports\demo\one"
Write-Host "now start the unchanged shop in a third terminal:  python -m aitaf.sampleapp serve --open-login --port 8793"
