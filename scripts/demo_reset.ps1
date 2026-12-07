# Remove the demo output so every take starts clean. Deletes only reports\demo.
$target = Join-Path (Split-Path $PSScriptRoot -Parent) "reports\demo"
if (Test-Path $target) { Remove-Item -Recurse -Force $target; Write-Host "removed $target" }
else { Write-Host "nothing to remove" }
New-Item -ItemType Directory -Force $target | Out-Null
Write-Host "demo folder is empty and ready"
