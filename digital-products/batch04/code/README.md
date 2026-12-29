# Peedeefff offline JavaScript utility kits — batch 04

Six different reusable utilities for practical meeting planning, international collaboration, file-name review, design QA, editing, and link hygiene. Each is original implementation source, a synthetic JSON fixture, a runnable example output, a task-specific README, and an original labeled workflow diagram. All run locally with Node.js 18+ (tested with 24.24.0); no packages, credentials, network requests, calendar calls, file changes, or data uploads. The common runner reads only the explicitly supplied JSON file and writes a result to stdout. Use synthetic data first.

## Start

Run from this directory:

```sh
node run.mjs meeting-agenda meeting-agenda/sample.json
node run.mjs event-range event-range/sample.json
node run.mjs filename-preview filename-preview/sample.json
node run.mjs contrast-check contrast-check/sample.json
node run.mjs text-metrics text-metrics/sample.json
node run.mjs link-review link-review/sample.json
node --test test.mjs
```

Each command returns structured JSON; invalid inputs give a local error and nonzero exit status. Copy a sample file to your private working folder and change its inputs, supplying that file explicitly. Each kit also exports `run(input)` for reuse in local code. Do not use public copies for personal or sensitive business data. A preview/check is not a completed external action or assurance of safety.

| Kit | Practical purpose | Result |
|---|---|---|
| [Meeting agenda](meeting-agenda/README.md) | Keep topics inside a meeting's actual time budget | Minute-by-minute plan or transparent shortfall |
| [Event range](event-range/README.md) | Give colleagues exact event times in their zones | UTC instants, elapsed seconds and zoned views |
| [Filename preview](filename-preview/README.md) | Review names before manually renaming files | Suggestions, collision and device-name flags |
| [Contrast check](contrast-check/README.md) | Review solid foreground/background design choices | Contrast ratio, AA/AAA text thresholds |
| [Text metrics](text-metrics/README.md) | Estimate content length and reading time | Locale-dependent text metrics |
| [Link review](link-review/README.md) | Inspect a list of links without opening them | Redacted origins and syntax-review warnings |

## Verification and boundaries

43 automated Node tests (36 behavior cases, six actual sample CLI executions and one malformed-command case) passed. Tested locally on Node 24.24.0; other versions, live accounts, actual files, URL destinations and visual compliance were not tested. These kits use the Node standard library alone; the contrast calculation implements the published [W3C contrast criterion](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) in original code rather than copying third-party code.

`manifest.json` lists the six kits and paths. Sample outputs can be regenerated with the commands above; nothing is automatically written by the tools.
