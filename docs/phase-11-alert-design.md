# Phase 11 — Alerts and evidence

8 December 2026. Status: current factual event/evidence design recorded.

| Category | Meaning | Operator wording |
| --- | --- | --- |
| `zone_entry` | Known-outside to definite-inside transition for an ordinary current track | Person entered restricted zone |
| `possible_zone_entry` | Transition recovered through bounded geometric continuity | Possible entry; track continuity inferred |
| Runtime error | Acquisition, inference, persistence or cleanup failed | Explicit session failure and supporting error |

The baseline has no severity scale or probability of malicious intent. Detector
confidence describes its person observation; it is not a calibrated intrusion
confidence or identity match. An event explanation describes the triggering rule.

Events store UTC creation time plus source-relative time/frame index, UUID,
session ID, zone/temporary track ID, confidence, bottom-centre and snapshot
reference. Schema version 2 adds optional continuity details; old version-1
records remain readable. IDs have meaning only within a session.

Each event's JPEG includes person boxes, zone, labels and the triggering banner.
Write a temporary image, rename successfully, then insert the event. On ordinary
failure, remove temporary/new evidence and fail the session. Unique IDs and
refusal to replace existing images prevent silent duplicate overwrite. A crash
between filesystem and SQLite operations can leave an orphan image; these two
systems do not provide a shared crash-atomic transaction.

No extra ordinary entry cooldown is imposed: confirmed exit rearms the track.
Inferred recovery requires confirmation independently. Global suppression could
hide a second person's entry and is not added without evidence.

Optional complete-run annotated MP4 is implemented. A bounded pre/post-event
video buffer is not. History previews saved JPEGs and exports JSON references,
not embedded images. Back up SQLite and its evidence directories together while
monitoring is stopped. Audible/remote alerts remain outside the baseline.

Tests cover restart/export, duplicates, failed snapshot encoding, failed insert,
path containment and schema compatibility. A real camera crossing remains a
separate acceptance step, not something an annotated still image proves.
