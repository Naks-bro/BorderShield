# Phase 12 — Storage and operator interface

8 December 2026. Status: previously approved SQLite/Streamlit choices reconciled
with current code and tests. No new service or schema migration is proposed.

## Storage choice

| Option | Practical consequence |
| --- | --- |
| Writable JSON event files | Simple individual records, but indexed filtering, uniqueness and concurrent updates require extra application logic |
| SQLite plus JSON payloads and JPEGs | One local database provides transactional indexed records and UUID uniqueness while preserving flexible versioned payloads |

SQLite was selected in the approved development plan. `sessions` contains session
IDs, UTC creation, state and JSON settings/result. `events` contains unique ID,
session, UTC/source times, category, zone, track and complete JSON. Session/time
and creation indexes support queries. Connections are scoped and closed;
foreign keys are enabled, filters are parameterized and JSON validity enforced.
There is no ORM, HTTP storage service or second writable JSON event log.

Images live under `data/sessions/<session>/snapshots/`; paths are relative to the
data root and resolved with containment checks. JSON export supports selected
events or session/all history. Runtime outputs and weights remain ignored.

## Operator flow

Setup chooses a local file or camera index, explicit weights and effective
settings. Load the first frame and draw normalized polygon vertices with undo,
clear and confirm. Invalid geometry prevents monitoring. Active sessions lock
source/model/zone changes.

Monitor shows the bounded latest preview, start/pause/resume/stop, lifecycle/error,
counts, processing FPS and CPU/RSS. Session state owns the existing controller;
periodic UI refresh must not instantiate another worker or reload the model.
History filters sessions, displays saved evidence and exports JSON.

Run `.venv/bin/python -m streamlit run src/bordershield/app.py` from the repository,
then open the printed HTTP URL. The bundled `frontend/index.html` is a child
component requiring Streamlit data; opening it directly shows no source image.
Camera indices refer to the server machine, not the browser's device.

Current limits: single local operator, loopback server defaults, no authentication
or remote deployment validation, and no high-volume history pagination benchmark.
The UI/integration tests exercise worker preservation and persistence semantics;
physical-camera and operator usability trials remain pending.
