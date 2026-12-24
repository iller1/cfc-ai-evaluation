# Trusted local process. No diagnostic JSON or caller clock accepted.
$ErrorActionPreference = 'Stop'
try {
    $src = Join-Path $PSScriptRoot 'baseline\M6AuthorizationCore_v0.3.cs'
    $bridge = Join-Path $PSScriptRoot 'baseline\TestBridge.cs'
    if ((Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash -ne '88D8071487DA70FAC2A0CC0ECDF19E158A39CE50D48C15DD9058FF57A842C16C') { exit 11 }
    if ((Get-FileHash -LiteralPath $bridge -Algorithm SHA256).Hash -ne 'B281EC0F8038842DB9620BD695FCDE04637345ADD9EAA5D67B21D97F581462CF') { exit 11 }
    Add-Type -TypeDefinition ((Get-Content -LiteralPath $src -Raw) + "`n" + (Get-Content -LiteralPath $bridge -Raw)) -Language CSharp
    # Exactly one request over a private subprocess pipe, not a file/report.
    $raw = [Console]::In.ReadToEnd()
    if ($raw.Length -gt 131072) { exit 11 }
    $v = $raw | ConvertFrom-Json
    $p = New-Object 'System.Collections.Generic.Dictionary[string,string]'
    foreach ($prop in $v.policy.PSObject.Properties) { $p.Add($prop.Name,[string]$prop.Value) }
    $decision = [M6LabV03.TestBridge]::Run(
       [Convert]::FromBase64String($v.request),
       [Convert]::FromBase64String($v.signature),
       [Convert]::FromBase64String($v.payload),
       [Convert]::FromBase64String($v.policyBytes),
       [Convert]::FromBase64String($v.certificate),
       $p, [string]$v.policyHash, [string]$v.certHash, [DateTime]::UtcNow)
    if ($decision -ceq 'ELIGIBLE_FOR_ATOMIC_GATE_ONLY') { exit 0 }
    exit 10
} catch { [Console]::Error.WriteLine($_.Exception.Message); exit 11 }
