# Windows, si la compu no tiene Node: lo trae de nodejs.org a .f100k\node (sin permisos de administrador) y sigue con el instalador.
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$n = Join-Path $HOME '.f100k\node'; $exe = Join-Path $n 'node.exe'; $orden = Join-Path $PSScriptRoot 'estilos.mjs'
$hay = Get-Command node -ErrorAction SilentlyContinue
if ($hay -and [int]((& node -p 'process.versions.node.split(String.fromCharCode(46))[0]')) -ge 18) { & node $orden instalar; exit $LASTEXITCODE }
if (-not (Test-Path $exe)) {
  $a = if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64') { 'arm64' } else { 'x64' }; $u = 'https://nodejs.org/dist/latest-v24.x'
  $sumas = (Invoke-WebRequest "$u/SHASUMS256.txt" -UseBasicParsing).Content -split "`n"; $l = ($sumas | Where-Object { $_ -match "node-v[\d.]+-win-$a\.zip$" } | Select-Object -First 1).Trim() -split '\s+'
  $t = Join-Path $env:TEMP ('f100k-' + [guid]::NewGuid()); New-Item -ItemType Directory $t | Out-Null
  Write-Host 'Descargando Node...'; $z = Join-Path $t $l[1]; Invoke-WebRequest "$u/$($l[1])" -OutFile $z -UseBasicParsing
  if ((Get-FileHash $z -Algorithm SHA256).Hash -ne $l[0]) { throw 'La descarga llego incompleta. Corre esto otra vez.' }
  Expand-Archive $z $t; New-Item -ItemType Directory (Split-Path $n) -Force | Out-Null; Move-Item (Join-Path $t ($l[1] -replace '\.zip$', '')) $n; Remove-Item $t -Recurse -Force
}
Write-Host "NODE $exe"; & $exe $orden instalar; exit $LASTEXITCODE
