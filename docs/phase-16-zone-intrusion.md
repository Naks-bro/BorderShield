# Phase 16 — Restricted-zone implementation

8 December 2026. Status: implemented geometry/entry workflow verified by the
passing deterministic suite; camera demonstration remains open.

The application stores one polygon as normalized JSON. Validation rejects fewer
than three distinct vertices, repeated vertices, zero area, self-intersections,
invalid numeric values and coordinates outside [0,1]. Inputs are bounded to
64 vertices and 64 KiB for loaded JSON. Concave valid polygons are supported.

Classify each tracked person's bottom-centre relative to polygon edges and the
configured shorter-side margin. A known outside-to-inside transition emits one
entry; initial inside does not. Boundary ambiguity preserves membership briefly,
prolonged ambiguity expires it, and definite exit rearms the track. Session reset
and stale state prevent inherited crossings. Optional inferred continuity remains
a separately labelled category, disableable for the strict baseline.

Synthetic geometry/trajectory tests cover concavity, scaling/aspect ratio, margin,
entry, benign near-boundary motion, jitter, initial occupancy, exit/re-entry,
expiry, missing frames, reused IDs, multiple people and session reset. Security
tests reject malformed/oversized geometry and extreme numeric inputs. These ran
in the fresh 100-test pass, not only a test collection.

The canvas supplies normalized vertices and supports undo/clear/confirm. Confirmed
valid geometry and matching source preview are required before Start is enabled.
Source/model/zone controls lock during active monitoring. A first-frame preview
is not itself proof that the final perspective/ground-position approximation is
appropriate; choose the zone on the actual camera view and stage a crossing.

No physically marked indoor-zone demonstration or labelled outdoor quality
evaluation is complete. Pixel geometry should not be interpreted as metric
world distance, national border location or authorization.
