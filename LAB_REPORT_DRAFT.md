# FIT4110 Buoi 3 – D4 Lab Report (partial; consumer steps pending)

## Team
- Team: D4
- Members: Dong Duc Hoang (1871020258), Nong Ngon Hai (1871020212), Bui Van Minh (1871020397), Nguyen Tuan Hung (1871020283).
- Provider, consumer and secretary roles: not assigned in the information received.
- Class: not provided.

## Contract and implementation
- Source contract supplied by the group: `C:\Users\ADMIN\Downloads\openapi_D4.yaml`.
- Submission copy: `openapi.yaml`, OpenAPI 3.0.3.
- Provider URL designated by the group: `http://26.129.221.86:8000`.
- Local reference provider: Python standard-library HTTP server, bind `0.0.0.0:8000`, fake in-memory records, `X-API-Key` and `X-Request-Id`.
- Routes: `GET /health`, `GET /v1/device-handovers/{handoverId}`, `POST /v1/device-handovers`.

## Provider/local checks completed
- Local API tests observed: `200` health; `200` authorized GET; `401` missing key; `403` viewer cannot POST; `400` invalid body; `201` create fake handover; `409` duplicate active device; `404` unknown handover.
- Each response echoes the supplied `X-Request-Id`. Local request/log evidence is in `evidence/local-verification.txt` and test output in `test_local_results.txt`.
- `http://26.129.221.86:8000/health` returned 200 when probed from the controlled machine. This is not a consumer-originated request.
- `demo-admin` was rejected with 401 by the group-designated provider endpoint. The provider must supply the correct lab-only key to the consumer; do not store it in this project.

## Consumer/Radmin evidence – pending
- D3 consumer candidate: `26.141.222.218`; D2 consumer candidate: `26.148.31.99`.
- Direct probes from the controlled machine to those IPs on port 8000 timed out. The consumer machines still need to call the provider endpoint themselves.
- No cross-machine success screenshot, matching consumer/provider request ID pair, or actual error-case screenshot yet.
- Record provider and consumer machine names and roles after the group assigns them.

## GitHub and submission – pending
- Private repository URL, instructor collaborator invitation, and pushed commit hash are not available yet.
- The repository scaffold is ready: `README.md`, `openapi.yaml`, `src/`, `postman/`, `registry.md`, `tickets.md`, `.gitignore`, `evidence/`.
- Do not mark the whole lab as passed until consumer evidence and private GitHub submission are complete.
