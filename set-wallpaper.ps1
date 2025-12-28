# BluetoothDefense Wallpaper Setter
# Usage: .\set-wallpaper.ps1 -ImagePath "C:\path\to\image.jpg" -Style "Span"

param(
    [Parameter(Mandatory=$true)]
    [string]$ImagePath,

    [ValidateSet("Fill", "Fit", "Stretch", "Tile", "Center", "Span")]
    [string]$Style = "Span"
)

# Style mapping
$styleMap = @{
    "Fill"    = "10"
    "Fit"     = "6"
    "Stretch" = "2"
    "Tile"    = "0"
    "Center"  = "0"
    "Span"    = "22"
}

$WallpaperStyle = $styleMap[$Style]

# Set registry keys
$RegPath = "HKCU:\Control Panel\Desktop"
Set-ItemProperty -Path $RegPath -Name WallpaperStyle -Value $WallpaperStyle
Set-ItemProperty -Path $RegPath -Name TileWallpaper -Value 0
Set-ItemProperty -Path $RegPath -Name Wallpaper -Value $ImagePath

# Apply using SystemParametersInfo
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public class Wallpaper {
    [DllImport("user32.dll", CharSet = CharSet.Auto)]
    public static extern int SystemParametersInfo(int uAction, int uParam, string lpvParam, int fuWinIni);
}
"@

$SPI_SETDESKWALLPAPER = 0x0014
$SPIF_UPDATEINIFILE = 0x01
$SPIF_SENDCHANGE = 0x02

[Wallpaper]::SystemParametersInfo($SPI_SETDESKWALLPAPER, 0, $ImagePath, $SPIF_UPDATEINIFILE -bor $SPIF_SENDCHANGE)

Write-Host "Wallpaper set to: $ImagePath" -ForegroundColor Cyan
Write-Host "Style: $Style (spanning across monitors)" -ForegroundColor Green
