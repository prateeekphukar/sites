# Locale-Aware Text Length and Reading Estimate

**Buyer/use case:** A content editor, blogger or teacher wants quick feedback on text volume and approximate reading time before publishing or assigning material.

![Text metrics workflow](diagram.svg)

```sh
node run.mjs text-metrics text-metrics/sample.json
```

## Input

- `text`: string up to 250,000 UTF-16 code units, possibly empty. Keep real private text local.
- `locale`: optional supported BCP 47 locale, default en.
- `wordsPerMinute`: optional integer 50–1000, default 220.

## Output and checks

CRLF and lone CR normalize to LF before counting. Word-like segments and grapheme clusters use Intl.Segmenter in the supplied locale; code-point count is separate. Lines count includes a trailing empty line after a final newline; empty input returns zero lines. Blank lines are whitespace-only. Reading seconds round up from words × 60 / WPM. This is a planning estimate, not a measurement of readers. The sample contains 9 words (depending on segmentation), a blank middle line and trailing empty line; use the accompanying expected JSON for exact tested runtime output. Empty input, punctuation-only input, combining marks and invalid locale/speed are covered by tests.

**Limitations:** Segmentation can vary by runtime/locale; no reading comprehension, language detection, page layout, dyslexia, or reading ability claims. No text is transmitted and the tool outputs counts, not the source text.
