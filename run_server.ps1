# Lab-only sample keys. Replace only with keys issued to your group; never commit real values.
$env:D4_API_KEY = 'demo-admin'
$env:D4_VIEWER_KEY = 'demo-viewer'
$env:PORT = '8000'
py -3 "$PSScriptRoot\src\server.py" 2>&1 | Tee-Object -FilePath "$PSScriptRoot\provider.log" -Append
