$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$source = Join-Path $PSScriptRoot 'M6AuthorizationCore_v0.3.cs'
if ((Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash -ne '88D8071487DA70FAC2A0CC0ECDF19E158A39CE50D48C15DD9058FF57A842C16C') { throw 'SOURCE_88D8071487DA70FAC2A0CC0ECDF19E158A39CE50D48C15DD9058FF57A842C16C_MISMATCH' }
Add-Type -TypeDefinition ((Get-Content -LiteralPath $source -Raw) + "`n" + (Get-Content -LiteralPath 'TestBridge.cs' -Raw)) -Language CSharp
function Decode($v) { if ($null -eq $v) { return $null }; return ,([Convert]::FromBase64String($v)) }
$rows = Get-Content -LiteralPath 'fixtures.json' -Raw | ConvertFrom-Json
$results = foreach ($r in $rows) {
    $d = New-Object 'System.Collections.Generic.Dictionary[string,string]'
    foreach ($prop in $r.policy.PSObject.Properties) { $d.Add($prop.Name,[string]$prop.Value) }
    $t = [DateTime]::ParseExact($r.now,"yyyy-MM-dd HH:mm:ss'Z'",[Globalization.CultureInfo]::InvariantCulture,[Globalization.DateTimeStyles]::AssumeUniversal -bor [Globalization.DateTimeStyles]::AdjustToUniversal)
    try { $actual = [M6LabV03.TestBridge]::Run((Decode $r.request),(Decode $r.signature),(Decode $r.payload),(Decode $r.policyBytes),(Decode $r.certificate),$d,$r.policyHash,$r.certHash,$t) } catch { $actual = 'ERROR: ' + $_.Exception.Message }
    [pscustomobject]@{id=$r.id; expected=$r.expected; actual=$actual; pass=($actual -ceq $r.expected)}
}
$results | Format-Table -AutoSize
$report = Join-Path $PSScriptRoot 'M6_AC_RESULTS.json'
[pscustomobject]@{version='0.3'; source_sha256=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash; results=@($results); passed=@($results | Where-Object {$_.pass}).Count; total=@($results).Count} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $report -Encoding UTF8
if (-not (Test-Path -LiteralPath $report -PathType Leaf)) { throw 'REPORT_NOT_WRITTEN' }
Write-Host ('REPORT: ' + $report)
Write-Host ('PASS: ' + @($results | Where-Object {$_.pass}).Count + '/' + @($results).Count)

if (@($results | Where-Object { -not $_.pass }).Count -gt 0) { exit 1 }
exit 0
