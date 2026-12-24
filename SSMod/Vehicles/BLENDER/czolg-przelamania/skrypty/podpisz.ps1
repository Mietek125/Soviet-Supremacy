param($Wej, $Wyj)
Add-Type -AssemblyName System.Drawing
Get-Content "$Wej/opisy.txt" -Encoding UTF8 | ForEach-Object { ,($_ -split '\|') } | Group-Object { $_[0] } | ForEach-Object {
  $s = [Drawing.Image]::FromFile("$Wej/$($_.Name).png"); $b = New-Object Drawing.Bitmap $s; $s.Dispose(); $g = [Drawing.Graphics]::FromImage($b); $g.SmoothingMode = 'AntiAlias'; $g.TextRenderingHint = 'AntiAliasGridFit'
  $f = New-Object Drawing.Font 'Segoe UI', 21, ([Drawing.FontStyle]::Bold), ([Drawing.GraphicsUnit]::Pixel); $p = New-Object Drawing.Pen ([Drawing.Color]::Yellow), 3
  foreach ($q in $_.Group) { $x = [int]$q[2]; $y = [int]$q[3]; $r = [int]$q[4]; if ($q[1] -eq 'T') { $g.DrawString($q[5], $f, [Drawing.Brushes]::White, $x, $y) } else { $g.DrawEllipse($p, $x-$r, $y-$r, 2*$r, 2*$r) } }
  $b.Save("$Wyj/superciezkie_$($_.Name).png"); $g.Dispose(); $b.Dispose() }
