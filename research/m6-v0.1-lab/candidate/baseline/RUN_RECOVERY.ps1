$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
Get-Content -LiteralPath SHA256SUMS.txt | ForEach-Object {
    $parts = $_ -split '\s+',2
    if ((Get-FileHash -LiteralPath $parts[1] -Algorithm SHA256).Hash -ne $parts[0]) { throw 'MANIFEST_MISMATCH' }
}
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\RUN_INTENT.ps1
if ($LASTEXITCODE -ne 0) { throw 'INTENT_FAILED' }
& python -I -B .\recovery_lab.py
exit $LASTEXITCODE
