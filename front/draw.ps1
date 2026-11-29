# Redraw entry.png: compose the HTML page, screenshot it in headless Chrome at 2x, then shrink.
param([string]$Target = "entry.png", [string]$Layout = "page.py")
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
if (-not $env:NE_DIR) { $env:NE_DIR = Split-Path -Parent $repo }
$chromeExe = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$html = Join-Path $repo "out\page.html"
$shot = Join-Path $repo "out\shot-2x.png"
python (Join-Path $PSScriptRoot $Layout)
if ($LASTEXITCODE -ne 0) { throw "page.py failed" }
$flags = @("--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
    "--user-data-dir=`"$(Join-Path $env:TEMP 'front-1128-profile')`"", "--force-device-scale-factor=2",
    "--window-size=1024,1024", "--virtual-time-budget=2000", "--screenshot=`"$shot`"",
    "`"$([Uri]::new($html).AbsoluteUri)`"")
$run = Start-Process -FilePath $chromeExe -ArgumentList $flags -WindowStyle Hidden -Wait -PassThru
if ($run.ExitCode -ne 0) { throw "Chrome screenshot failed" }
python (Join-Path $PSScriptRoot "export.py") $shot (Join-Path $repo $Target)
if ($LASTEXITCODE -ne 0) { throw "export.py failed" }
