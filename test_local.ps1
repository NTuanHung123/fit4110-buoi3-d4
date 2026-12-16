# Local contract checks. Requires run_server.ps1 already running in another terminal.
$base = 'http://127.0.0.1:8000'
$admin = @{ 'X-API-Key' = 'demo-admin' }
$viewer = @{ 'X-API-Key' = 'demo-viewer' }
function Check($label, $method, $path, $headers, $body, $id) {
  $h = @{}; if ($headers) { $headers.GetEnumerator() | ForEach-Object { $h[$_.Key] = $_.Value } }; $h['X-Request-Id'] = $id
  try { $r = Invoke-WebRequest -Uri "$base$path" -Method $method -Headers $h -ContentType 'application/json' -Body $body -SkipHttpErrorCheck -TimeoutSec 5; "$label status=$($r.StatusCode) responseId=$($r.Headers['X-Request-Id']) body=$($r.Content)" }
  catch { "$label ERROR $($_.Exception.Message)" }
}
Check 'health' 'GET' '/health' @{} $null 'buoi3-D4-local-health-01'
Check 'get-missing-auth' 'GET' '/v1/device-handovers/HD001' @{} $null 'buoi3-D4-local-401-01'
Check 'get-ok' 'GET' '/v1/device-handovers/HD001' $admin $null 'buoi3-D4-local-get-01'
Check 'post-forbidden' 'POST' '/v1/device-handovers' $viewer '{"deviceId":"DV010","sender":"Nguyen Van A","receiver":"Nguyen Van B","handoverDate":"2026-12-15","condition":"GOOD"}' 'buoi3-D4-local-403-01'
Check 'post-invalid' 'POST' '/v1/device-handovers' $admin '{"deviceId":"DV010","condition":"BAD"}' 'buoi3-D4-local-400-01'
$device = 'DVTEST' + (Get-Date -Format 'HHmmssfff')
$valid = '{"deviceId":"' + $device + '","sender":"Nguyen Van A","receiver":"Nguyen Van B","handoverDate":"2026-12-15","condition":"GOOD","note":"Lab 3 fake data"}'
Check 'post-created' 'POST' '/v1/device-handovers' $admin $valid 'buoi3-D4-local-201-01'
Check 'post-conflict' 'POST' '/v1/device-handovers' $admin $valid 'buoi3-D4-local-409-01'
Check 'get-not-found' 'GET' '/v1/device-handovers/HD999' $admin $null 'buoi3-D4-local-404-01'
