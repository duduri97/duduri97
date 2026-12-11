<#
.SYNOPSIS
  Queries Cloudflare Analytics Engine (`portfolio_demo_events`) for live demo
  visits, first-action conversion, and active dwell seconds (active_15s / active_30s).
.NOTES
  Requires environment variables:
    $env:CLOUDFLARE_ACCOUNT_ID
    $env:CLOUDFLARE_API_TOKEN   (Read-only Account Analytics permission)
#>
param(
    [int]$Days = 7,
    [string]$Environment = "production"
)

$ErrorActionPreference = "Stop"
$accountId = $env:CLOUDFLARE_ACCOUNT_ID
$apiToken  = $env:CLOUDFLARE_API_TOKEN

if (-not $accountId -or -not $apiToken) {
    Write-Output "CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN are required."
    Write-Output "Create a read-only Account Analytics token in Cloudflare Dashboard and set both env vars."
    exit 1
}

$sinceUtc = (Get-Date).ToUniversalTime().AddDays(-$Days).ToString("yyyy-MM-dd HH:mm:ss")
$sql = @"
SELECT blob1 AS site,
       blob2 AS event,
       blob3 AS source,
       SUM(_sample_interval * double1) AS records,
       SUM(_sample_interval * double2) AS active_seconds
FROM portfolio_demo_events
WHERE blob4 = '$Environment'
  AND timestamp >= toDateTime('$sinceUtc')
GROUP BY blob1, blob2, blob3
ORDER BY site, event, source
"@

$url = "https://api.cloudflare.com/client/v4/accounts/$accountId/analytics_engine/sql"
$resp = Invoke-RestMethod -Method Post -Uri $url `
    -Headers @{ "Authorization" = "Bearer $apiToken" } `
    -Body $sql -ContentType "text/plain"

Write-Output "=== Cloudflare Portfolio Demo Analytics (Last $Days days, env=$Environment) ==="
if ($resp.data -and $resp.data.Count -gt 0) {
    $resp.data | Format-Table site, event, source, records, active_seconds -AutoSize
} else {
    Write-Output "(No events recorded in the selected window)"
}
