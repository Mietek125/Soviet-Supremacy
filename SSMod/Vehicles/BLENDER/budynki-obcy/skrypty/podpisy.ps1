# podpisy.ps1 <obraz z katalog.py> <wynik.png> <kolumny> <podpisy rozdzielone srednikiem>
param($Wej,$Wyj,[int]$N,$Podpisy)
Add-Type -AssemblyName System.Drawing
$a=[Drawing.Image]::FromFile($Wej); $b=New-Object Drawing.Bitmap $a; $a.Dispose(); $g=[Drawing.Graphics]::FromImage($b); $g.TextRenderingHint='AntiAlias'; $f=New-Object Drawing.Font 'Segoe UI',24,([Drawing.FontStyle]::Bold),([Drawing.GraphicsUnit]::Pixel); $i=0
foreach($t in $Podpisy.Split(';')){ $g.DrawString($t,$f,[Drawing.Brushes]::White,(($i % $N)*380+12),([math]::Floor($i/$N)*444+5)); $i++ }
$b.Save($Wyj); $g.Dispose(); $b.Dispose()
