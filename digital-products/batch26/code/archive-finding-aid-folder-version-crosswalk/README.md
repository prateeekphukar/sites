# Archive Finding Aid Folder Version Crosswalk

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs archive-finding-aid-folder-version-crosswalk archive-finding-aid-folder-version-crosswalk/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Collection, distinct oldVersion/newVersion. Expected type expected id/folder and exact scope/versions, oldSeries/oldBox/oldSlot, newSeries/newBox/newSlot, state moved/unchanged. Observed type observed same collection/folder, new version, series/box/slot and state, unique id/evidence. Move type move exact old/new versions and locations/id/evidence only when changed.

## Evidence policy
Positive slot 1–50, locations exact; correct final location alone insufficient when prior move link wrong. Duplicate new locations held; unchanged explicitly no move. No actual renumbering, handling or access.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic aliases only; no real archive records, people, genealogy/DNA/identity inference, ownership, retention, conservation, legal status, access or external actions.
