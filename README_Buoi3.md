# FIT4110 Buoi 3 - Nhom D4 (AssetDesk: Device Handover)

## Contract
`openapi_Buoi3.yaml` is copied from the user-provided D4 contract. Business routes use `/v1/device-handovers`; authentication uses `X-API-Key`; all responses echo `X-Request-Id` and server logs are JSON lines containing the same ID.

## Start the provider API on Windows
Open PowerShell in this folder and run:

```powershell
.\run_server.ps1
```

The server binds to `0.0.0.0:8000` for LAN access. Keep that terminal open. The script uses the lab-only sample keys `demo-admin` and `demo-viewer`; they are not real credentials and must not be presented as production JWT authentication.

## Local checks
Open a second PowerShell terminal and run:

```powershell
.\test_local.ps1
```

Expected status codes include health 200, missing key 401, viewer POST 403, invalid body 400, valid POST 201, duplicate active device 409, and unknown handover 404. Data is in memory and resets when the server restarts.

## Radmin cross-machine check
Use the provider's actual Radmin IPv4 address from `ipconfig` / Radmin VPN. The consumer must call `http://<provider-radmin-ip>:8000/health` and the endpoint from their separate Windows machine. Send a unique `X-Request-Id` and include the admin demo key header for the authorized write/read demonstration. The provider terminal should print a JSON log line with exactly the same ID. Do not mark this done using localhost evidence.

## Lab submission status
Local API and local test script are provided. Cross-machine screenshots/log evidence, actual provider/consumer identities, the Radmin IP, instructor GitHub collaborator invitation, private repository URL, and pushed commit require the group's real setup and must be completed by the group. No real keys or personal data belong in Git.
