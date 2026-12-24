$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
& python -B .\verify_manifest.py
if ($LASTEXITCODE -ne 0) { throw 'INTEGRITY_FAILED' }
& python -c "import cryptography; from cryptography import x509; assert hasattr(x509.Certificate, 'not_valid_before_utc'); print(cryptography.__version__)"
if ($LASTEXITCODE -ne 0) { throw 'CRYPTography >= 42 REQUIRED; install in your chosen Python environment and retry' }
$run = Join-Path (Split-Path -Parent $PSScriptRoot) ('M6_E2E_RUN_' + (Get-Date -Format 'yyyyMMdd_HHmmss_fff'))
New-Item -ItemType Directory -Path $run | Out-Null
& python -B .\test_candidate.py --mode native --report (Join-Path $run 'M6_NATIVE_E2E_RESULTS.json') 2>&1 | Tee-Object -FilePath (Join-Path $run 'M6_NATIVE_CONSOLE.txt')
$nativeStatus = $LASTEXITCODE
$legacy = Join-Path $run 'legacy'
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'baseline') -Destination $legacy -Recurse
Push-Location -LiteralPath $legacy
try {
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\RUN_RECOVERY.ps1 2>&1 | Tee-Object -FilePath (Join-Path $run 'M6_LEGACY_CONSOLE.txt')
    $legacyStatus = $LASTEXITCODE
    & python -B .\atomic_lab.py --eligibility ELIGIBLE_FOR_ATOMIC_GATE_ONLY --report M6_ATOMIC_RESULTS.json 2>&1 | Tee-Object -FilePath (Join-Path $run 'M6_LEGACY_ATOMIC_CONSOLE.txt')
    $atomicStatus = $LASTEXITCODE
} finally { Pop-Location }
[pscustomobject]@{native_exit=$nativeStatus; legacy_exit=$legacyStatus; atomic_exit=$atomicStatus; disposition='REVIEW_REQUIRED_NOT_PROMOTED'} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $run 'RUN_STATUS.json') -Encoding UTF8
Write-Host ('RESULTS: ' + $run)
if ($nativeStatus -ne 0 -or $legacyStatus -ne 0 -or $atomicStatus -ne 0) { exit 1 }
exit 0
