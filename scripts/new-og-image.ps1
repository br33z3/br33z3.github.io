param(
  [Parameter(Mandatory = $true)][string]$Slug,
  [Parameter(Mandatory = $true)][string]$Kicker,
  [Parameter(Mandatory = $true)][string]$Line1,
  [Parameter(Mandatory = $true)][string]$Line2,
  [Parameter(Mandatory = $true)][string]$Footer
)

Add-Type -AssemblyName System.Drawing
$out = Join-Path $PSScriptRoot '..\assets\images\experimental'
New-Item -ItemType Directory -Force $out | Out-Null
$file = Join-Path $out "$Slug.png"

$bmp = New-Object System.Drawing.Bitmap 1200, 630
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = 'AntiAlias'
$g.TextRenderingHint = 'AntiAliasGridFit'
$g.Clear([System.Drawing.Color]::FromArgb(13, 13, 13))

$green = [System.Drawing.Color]::FromArgb(181, 232, 83)
$pen = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(28, 28, 28)), 1
for ($x = 0; $x -le 1200; $x += 40) { $g.DrawLine($pen, $x, 0, $x, 630) }
for ($y = 0; $y -le 630; $y += 40) { $g.DrawLine($pen, 0, $y, 1200, $y) }

$bG = New-Object System.Drawing.SolidBrush $green
$bW = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(240, 240, 240))
$bD = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(150, 150, 150))
$g.FillRectangle($bG, 0, 0, 14, 630)

$fK = New-Object System.Drawing.Font 'Consolas', 26, ([System.Drawing.FontStyle]::Bold)
$fF = New-Object System.Drawing.Font 'Consolas', 24

$size = 62
do {
  $fT = New-Object System.Drawing.Font 'Segoe UI', $size, ([System.Drawing.FontStyle]::Bold)
  $w = [Math]::Max($g.MeasureString($Line1, $fT).Width, $g.MeasureString($Line2, $fT).Width)
  $size -= 2
} while ($w -gt 1090 -and $size -gt 30)

$g.DrawString($Kicker, $fK, $bG, 70, 70)
$g.DrawString($Line1, $fT, $bW, 62, 190)
$g.DrawString($Line2, $fT, $bG, 62, 300)
$g.DrawString($Footer, $fF, $bD, 70, 520)
$g.DrawString('./br33z3', $fK, $bG, 960, 515)

$bmp.Save($file, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose()
$bmp.Dispose()
Write-Output $file
