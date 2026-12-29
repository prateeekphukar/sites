# Internal SKU Check Suffix

**Practical use:** A product maker or small warehouse manually transcribes internal identifiers and wants a cheap secondary check for some typing errors without assigning any official barcode.

![Illustration](diagram.svg)

```sh
node run.mjs sku-checksum sku-checksum/sample.json
```

## Input

- `skus`: optional list (up to 500) of unique canonical identifiers. Each must be 1–40 ASCII characters from uppercase A–Z, digits 0–9, with single hyphens separating nonempty components. No automatic normalization, lowercase, space or path processing.
- `labels`: optional list (up to 500) of previously generated labels to verify, with the exact format SKU~NN.
- At least one list must be nonempty.

## Algorithm and output

Start from 0. For each canonical ASCII character, set state = (state × 37 + ASCII code) modulo 97. Append "~" plus the state as a two-digit decimal check suffix (00–96). The scheme is intentionally simple, deterministic and documented as PEEDEEFFF-INTERNAL-ROLL37-MOD97-v1. Verification reports a list index and match/mismatch or format error, without echoing rejected strings. It is not cryptographic, and distinct IDs can share suffixes.

The sample generates BOX-RED-001~13 and KIT-SAMPLE-9~40. It correctly flags a made-up checksum BOX-RED-001~00 and malformed label. The tests include independently computed A~65, AB~46, AB1~05.

**Limitations:** Human-readable local labels only; not barcode encoding, verification of a real stock record, authenticity, unique IDs, GS1, UPC, EAN, or regulatory label compliance. Do not resell identifiers as officially allocated or use this checksum as a safety/security control.
