# Redacted HTTP(S) Link Review

**Buyer/use case:** A developer, editor or small team has an explicitly supplied list of URLs and wants clean origin labels and obvious syntax issues before separately controlling what links to use or share.

![Redacted URL workflow](diagram.svg)

```sh
node run.mjs link-review link-review/sample.json
```

## Input

- `urls`: 1–500 strings (max 4096 characters each). Each must be a complete absolute HTTP(S) URL; whitespace, backslashes, control/format characters, malformed percent escapes and embedded credentials are rejected.
- Example includes https://example.com/project/summary?token=fictional#review and an invalid javascript: URL. Only fictional data.

## Output and checks

Use the local URL parser without making any requests. Results retain the list's 1-based index, normalized origin, and flags; raw input text, URL paths, query strings and fragments are not echoed. The flags identify plain HTTP, punycode hostnames requiring human review, localhost/numeric hosts, explicit non-default ports, and redacted components. Embedded credentials, non-HTTP protocols and invalid URLs are rejected; the raw rejected strings are not returned. For the first sample, display origin is https://example.com and path/query/fragment redaction is marked.

**Limitations:** A parsed URL is not a verified safe or trustworthy destination. No DNS requests, reputation checks, redirects, HTTP requests or security scanning. Origin alone may still contain sensitive customer or internal hostnames; review locally before sharing a report. The tool does not open, rewrite or transmit links and is not a phishing detector.
