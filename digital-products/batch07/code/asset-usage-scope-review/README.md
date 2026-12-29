# Asset Scope Review

**Use case:** Creators organizing permission records. Compare exact asset/permission-version/channel and inclusive scheduled dates with provided permission intervals.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs asset-usage-scope-review asset-usage-scope-review/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
plannedUse object assetId, permissionVersion, channel, start/end YYYY-MM-DD; permissions[] id/assetId/version/channels/from/through/status (allow/deny/unknown)/reference.

## Behavior
An old version does not establish current scope. Separate allow intervals are not merged; an explicit full interval is needed.

## Review and limits
Holds where a matching full interval reference is absent or contradictory/unknown metadata overlaps. Do not infer legal rights. No network access, actual external actions, or file modification by the utility. All examples synthetic.

![Workflow diagram](diagram.svg)
