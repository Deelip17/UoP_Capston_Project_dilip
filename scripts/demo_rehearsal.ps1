# Rehearsal of the whole demo (docs/user-guide/DEMO_RUNBOOK.md).
# It runs every command of steps D3 to D11 in order and checks that each prints what the
# video script says it will. Run it BEFORE you record; it does not record anything.
#
#   Terminal B (leave running): the shop with the changed password field
#     python -m aitaf.sampleapp serve --open-login --port 8792 --mutation M-password-id --mutation M-password-class --mutation M-password-xpath
#   Terminal A (this script):
#     .\scripts\demo_rehearsal.ps1            (headless, quickest, about 6 minutes)
#     .\scripts\demo_rehearsal.ps1 -Headed    (Chromium visible, as in the video, about 10 minutes)
#     .\scripts\demo_rehearsal.ps1 -Headed -WindowPos 1920,0   (browser on the second screen)
#
# It deletes and recreates reports\demo (and nothing else). Afterwards run
# .\scripts\demo_reset.ps1 again so that the real take starts clean.
param([switch]$Headed, [string]$WindowPos = "")

$root = Split-Path $PSScriptRoot -Parent
Set-Location $root
$shop = "http://127.0.0.1:8792"
$db = "reports/demo/steps.db"
$headedArgs = @(); if ($Headed) { $headedArgs = @("--headed"); if ($WindowPos) { $headedArgs += @("--window-pos", $WindowPos) } }
$results = New-Object System.Collections.ArrayList

function Show-Result($name, $ok, $detail) {
    $tag = if ($ok) { "OK  " } else { "FAIL" }
    Write-Host ("{0} {1}  {2}" -f $tag, $name, $detail)
    [void]$results.Add([pscustomobject]@{ Step = $name; Ok = $ok })
}

# Run a command line, show its last lines, and check that the output matches $expect.
function Step($name, [scriptblock]$command, $expect) {
    Write-Host ""
    Write-Host "== $name"
    $out = (& $command 2>&1 | ForEach-Object { "$_" }) | Out-String
    $lines = $out -split "`r?`n" | Where-Object { $_.Trim() }
    $lines | Select-Object -Last 4 | ForEach-Object {
        $t = $_.Trim(); if ($t.Length -gt 150) { $t = $t.Substring(0, 150) + "..." }
        Write-Host "   $t"
    }
    $script:last = $out
    Show-Result $name ($out -match $expect) "(expects: $expect)"
}

# 0. the shop must be answering, otherwise every test fails at once (about 25 ms each)
Write-Host "== D0 the shop must be running in Terminal B"
try { $code = (Invoke-WebRequest "$shop/login" -UseBasicParsing -TimeoutSec 5).StatusCode } catch { $code = 0 }
if ($code -ne 200) {
    Write-Host "FAIL the shop does not answer at $shop. Start it in Terminal B (see the top of this file), then run this script again."
    exit 1
}
Show-Result "D0 shop answers" $true "(HTTP 200 at $shop/login)"

& "$PSScriptRoot\demo_reset.ps1" | Out-Null

Step "D3 analyze" { python -m aitaf analyze --input data/requirements/demo_requirements.md --db $db } "7 ready, 1 flagged"
Step "D4 generate" { python -m aitaf generate --db $db } "21 test cases"
Step "D4 approve the first case by hand" { python -m aitaf review --db $db --approve TC-EAE9074F-01 } "TC-EAE9074F-01 -> Approved"
$ids = python -m aitaf review --db $db --list | ForEach-Object { ($_ -split '\s+')[0] } | Where-Object { $_ -like 'TC-*' }
foreach ($id in $ids) { python -m aitaf review --db $db --approve $id 2>$null | Out-Null }
$approved = @(python -m aitaf review --db $db --list | Where-Object { $_ -match "Approved" }).Count
Show-Result "D4 approve the rest" ($approved -eq 21) "($approved of 21 approved)"

Step "D5 script (first version, page flow off)" { python -m aitaf script --db $db --out-dir reports/demo/before/scripts --base-url $shop --pages data/dom/shop --no-page-flow } "21 scripts written"
Step "D5 execute with healing" { python -m aitaf execute --scripts reports/demo/before/scripts --base-url $shop --db $db --evidence reports/demo/before/runs --heal --baseline data/dom/shop @headedArgs } "15 passed, 6 failed"
Step "D5 diagnose" { python -m aitaf diagnose --db $db --evidence reports/demo/before/runs } "6 failures analysed in 1 cluster"

# D6: one failing test in a visible browser on an unchanged shop (port 8793, started and stopped here)
Copy-Item reports\demo\before\scripts reports\demo\one -Recurse
Get-ChildItem reports\demo\one\tests\test_*.py | Where-Object { $_.Name -ne 'test_tc_5372a273_01.py' } | Remove-Item
$shop2 = Start-Process python -ArgumentList "-m", "aitaf.sampleapp", "serve", "--open-login", "--port", "8793" -PassThru -WindowStyle Hidden
Start-Sleep -Seconds 3
Step "D6 one test in a visible browser" { python -m aitaf execute --scripts reports/demo/one --base-url http://127.0.0.1:8793 --db reports/demo/one.db --evidence reports/demo/oneruns --headed --slow-mo-ms 500 --timeout-ms 3000 } "FAILED +TC-5372A273-01"
Stop-Process -Id $shop2.Id -Force -ErrorAction SilentlyContinue

Step "D7 script (with the fix)" { python -m aitaf script --db $db --out-dir reports/demo/steps/scripts --base-url $shop --pages data/dom/shop } "21 scripts written.*0 rejected"
Step "D7 execute after the fix" { python -m aitaf execute --scripts reports/demo/steps/scripts --base-url $shop --db $db --evidence reports/demo/steps/runs --heal --baseline data/dom/shop @headedArgs } "21 passed, 0 failed"
Step "D8 report" { python -m aitaf report --db $db --evidence reports/demo/steps/runs } "Pass rate: 100"
Step "D8 dashboard" { python -m aitaf dashboard --db $db --out reports/demo/steps/dashboard } "2 run"
Show-Result "D8 report page exists" ((Get-ChildItem reports\demo\steps\runs\*\report.html -ErrorAction SilentlyContinue).Count -ge 1) "(reports\demo\steps\runs\<run>\report.html)"
Show-Result "D8 dashboard page exists" (Test-Path reports\demo\steps\dashboard\dashboard.html) "(reports\demo\steps\dashboard\dashboard.html)"

Step "D9 healer refusal" { python -m aitaf heal --before data/dom/shop/products.html --after data/dom/shop/cart.html --primary id=add-backpack --name add_backpack --action click --error LookupError --message "no locator strategy matched" } "intent mismatch"
Step "D10 list the proposed repair" { python -m aitaf approve-heal --db $db } "shop.password"
$eventLine = ($last -split "`r?`n" | Where-Object { $_ -match "shop.password" } | Select-Object -First 1)
$event = if ($eventLine) { ($eventLine.Trim() -split '\s+')[0] } else { "" }
Step "D10 approve it" { python -m aitaf approve-heal --db $db --event $event --scripts reports/demo/steps/scripts } "version 2"

Step "D11 database tour" { python scripts/demo_db_summary.py $db } "healing_events"
Step "D11 healing events" { python scripts/demo_db_summary.py $db --table healing_events --limit 3 } "healing_events:"

Write-Host ""
$failed = @($results | Where-Object { -not $_.Ok })
if ($failed.Count -eq 0) { Write-Host "ALL $($results.Count) CHECKS PASSED. Now run .\scripts\demo_reset.ps1 and record." }
else { Write-Host "$($failed.Count) of $($results.Count) CHECKS FAILED:"; $failed | ForEach-Object { Write-Host "  - $($_.Step)" } }
