$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
Get-Content -LiteralPath SHA256SUMS.txt | ForEach-Object {
    $parts = $_ -split '\s+',2
    if ((Get-FileHash -LiteralPath $parts[1] -Algorithm SHA256).Hash -ne $parts[0]) { throw 'MANIFEST_MISMATCH' }
}
if (Test-Path -LiteralPath M6_AC_RESULTS.json) { throw 'Use a fresh extracted directory' }
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\RUN_TESTS.ps1
if ($LASTEXITCODE -ne 0) { throw 'AUTHORIZATION_TEST_FAILED' }
& python -I -B .\bridge_lab.py
exit $LASTEXITCODE
