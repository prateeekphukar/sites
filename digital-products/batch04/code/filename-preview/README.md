# Conservative Filename Review Planner

**Buyer/use case:** A small business, designer or student has a list of attachment or deliverable names and wants to review portability issues before manually renaming any files.

![Preview workflow](diagram.svg)

```sh
node run.mjs filename-preview filename-preview/sample.json
```

## Input

- `names`: 1–500 nonblank basename strings, max 400 UTF-16 code units. Directory separators, "." and ".." are rejected; there are no directory scans.
- `occupied`: optional up to 500 unrelated already-occupied basenames; supply manually if known. Do not assume the tool saw your directory.
- The synthetic sample includes Project Brief: Draft.pdf, reserved CON.txt and two names that map to the same suggestion.

## Output and checks

Names are normalized to NFC, trimmed, portability-sensitive punctuation/control/format characters and whitespace replaced with underscores, trailing dots/spaces removed and reserved Windows device stems prefixed with underscore. The tool does not claim full support for any filesystem. It flags case-insensitive proposed collisions, existing target collisions, ambiguous source names, targets matching another source, case/normalization-only changes and candidates over 240 UTF-8 bytes. No collision is auto-resolved and no truncation silently occurs. Review all flagged entries and actual directory contents before manually renaming. The fixture demonstrates Photos?2027.jpg and Photos*2027.jpg colliding on Photos_2027.jpg.

**Limitations:** This is a first-pass heuristic, not a guarantee of filesystem legality or unique/available filenames. Case folding, Unicode rules, maximum path lengths and filesystem semantics vary. No actual path reads, file renames, overwrites, deletion or writes occur.
