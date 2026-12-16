# Tickets and remaining work

## T-01: Cross-Radmin consumer evidence pending
- Reproduce: On D3 or D2 consumer machine, call `GET http://26.129.221.86:8000/health`, then call one protected v1 endpoint.
- Expected: HTTP response from provider; unique `X-Request-Id` is echoed and visible in provider log.
- Observed so far: provider health returned 200 when probed from controlled machine; direct probes to D3/D2 IPs timed out. No consumer-originated request or screenshots yet.
- Owner: consumer/provider group members to assign.

## T-02: Confirm demo API key for provider endpoint
- Reproduce: `GET /v1/device-handovers/HD001` at 26.129.221.86 with the sample `demo-admin` key.
- Observed: 401 UNAUTHORIZED. The sample key used by the local reference server is not accepted by that endpoint.
- Next: provider team should share an approved lab-only demo key with the consumer via their class workflow. Do not put it in this repository or report.

## T-03: GitHub private submission
- Pending: create/use private repository, invite instructor, push project, record commit hash.
- Missing: GitHub username of group owner and instructor username.
