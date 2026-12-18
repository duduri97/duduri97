<#
.SYNOPSIS
  Collects 14-day GitHub Traffic API metrics across the 6 portfolio repositories
  (including duduri97.github.io) and appends a new weekly row to metrics/WEEKLY_TRAFFIC_LOG.md.
.NOTES
  Uses $env:GITHUB_TOKEN (or local Git Credential Manager github.com token).
  Never prints or stores raw token values.
#>
param(
    [string]$Note = "Weekly automated snapshot",
    # Collect and print the row without appending it to the log.
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$tok = $env:GITHUB_TOKEN
if (-not $tok) {
    # When the console input encoding is UTF-8 with a preamble (system code page 65001),
    # Windows PowerShell 5.1 prefixes piped stdin with a BOM, and git rejects the first
    # line ("missing protocol field"). Pipe without a BOM, then restore the encodings.
    $noBom = New-Object System.Text.UTF8Encoding $false
    $prevOutputEncoding = $OutputEncoding
    $prevInputEncoding = $null
    try { $prevInputEncoding = [Console]::InputEncoding; [Console]::InputEncoding = $noBom } catch { }
    try {
        $OutputEncoding = $noBom
        $credOut = "protocol=https`nhost=github.com`n`n" | git credential fill 2>$null
    } finally {
        $OutputEncoding = $prevOutputEncoding
        if ($prevInputEncoding) { try { [Console]::InputEncoding = $prevInputEncoding } catch { } }
    }
    $pwLine = $credOut | Where-Object { $_ -like "password=*" }
    if ($pwLine) { $tok = $pwLine.Substring(9) }
}
if (-not $tok) {
    throw "No GitHub token found in GITHUB_TOKEN or Git Credential Manager."
}

$headers = @{
    "Authorization" = "Bearer $tok"
    "User-Agent"    = "duduri97-metrics-collector"
    "Accept"        = "application/vnd.github+json"
}

$repos = @("realtime-3d-twin", "spatial-openapi-sdk", "sql-tuning-lab", "spatial-data-qa", "duduri97", "duduri97.github.io")
$stats = @{}
$totalUniq = 0
$allRefs = @{}

foreach ($r in $repos) {
    $views = Invoke-RestMethod -Uri "https://api.github.com/repos/duduri97/$r/traffic/views" -Headers $headers
    $refs = Invoke-RestMethod -Uri "https://api.github.com/repos/duduri97/$r/traffic/popular/referrers" -Headers $headers
    $stats[$r] = "$($views.count) ($($views.uniques))"
    $totalUniq += [int]$views.uniques
    foreach ($rf in $refs) {
        if (-not $allRefs.ContainsKey($rf.referrer)) { $allRefs[$rf.referrer] = 0 }
        $allRefs[$rf.referrer] += [int]$rf.uniques
    }
}

$refSummary = if ($allRefs.Count -eq 0) {
    "(none)"
} else {
    ($allRefs.GetEnumerator() | Sort-Object Value -Descending | Select-Object -First 3 | ForEach-Object { "$($_.Key):$($_.Value)u" }) -join ", "
}

$today = (Get-Date).ToString("yyyy-MM-dd")
$row = "| **$today** | $($stats['realtime-3d-twin']) | $($stats['spatial-openapi-sdk']) | $($stats['sql-tuning-lab']) | $($stats['spatial-data-qa']) | $($stats['duduri97']) | $($stats['duduri97.github.io']) | **$totalUniq** | $refSummary | $Note |"

if ($DryRun) {
    Write-Output $row
    return
}

$logPath = Join-Path $PSScriptRoot "..\metrics\WEEKLY_TRAFFIC_LOG.md"
Add-Content -Path $logPath -Value $row -Encoding UTF8
Write-Output "Appended weekly traffic row for $today (Total Uniques=$totalUniq)"
