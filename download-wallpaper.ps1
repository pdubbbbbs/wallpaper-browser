# Download and optionally set a wallpaper from URL
param(
    [Parameter(Mandatory=$true)]
    [string]$Url,

    [string]$FileName = "wallpaper_$(Get-Date -Format 'yyyyMMdd_HHmmss').jpg",

    [switch]$SetAsWallpaper
)

$DownloadPath = "C:\Users\me510\Pictures\wallpaper_options"
if (!(Test-Path $DownloadPath)) {
    New-Item -ItemType Directory -Path $DownloadPath -Force | Out-Null
}

$FullPath = Join-Path $DownloadPath $FileName

Write-Host "Downloading wallpaper..." -ForegroundColor Cyan
Invoke-WebRequest -Uri $Url -OutFile $FullPath -UseBasicParsing

if (Test-Path $FullPath) {
    Write-Host "Saved to: $FullPath" -ForegroundColor Green

    if ($SetAsWallpaper) {
        & "$PSScriptRoot\set-wallpaper.ps1" -ImagePath $FullPath -Style "Span"
    }
} else {
    Write-Host "Download failed!" -ForegroundColor Red
}
