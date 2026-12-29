# Client Feedback Authority and Version Conflict Screen

**Practical use:** A designer or agency lead has disparate feedback declarations from a client and internal approver. They want to detect version drift, conflicting authority and missing decisions rather than guessing who wins.

![Original workflow](diagram.svg)

```sh
node run.mjs client-feedback-conflict-resolution client-feedback-conflict-resolution/sample.json
```

## Input shape

- `topics`: 1–500 unique IDs, explicit decisionVersion and list of 1–50 distinct authorizedAuthorities. All listed authorities are required to provide current-version feedback under this tool's conservative rule; use a manually established list.
- `feedback`: 0–500 entries with unique id, topicId, authorityId, version and decision from accept/reject/revise/defer. IDs, versions, and authority labels are exact after trimming.
- The software does not infer hierarchy, roles, ownership, date precedence or identity. Change the authorized list only after independent confirmation.

## Output

For each topic, group current feedback from authorized authorities; keep other-version feedback IDs for context. Missing current-authority feedback, unauthorized current declarations, contradictory current decisions and no current authorized feedback lead to hold, never arbitrate. Unmapped topics are retained separately and force review. If all specified authorities have current feedback and every such declaration agrees, report alignment metadata, not an approved decision. Multiple contradictory declarations even from the same authority hold. Only IDs and declared decision tags are output.

Synthetic example: hero-copy v2, lead says accept and client says revise: hold with both current declarations; client earlier v1 accept remains listed as other-version feedback. Footer v1 only requires client, whose accept aligns. No action is taken on either.

**Review boundary:** Cannot authenticate a person, establish permission, check actual message text, resolve a dispute, approve a change or communicate externally. Human authority and evidence need review before acting.
