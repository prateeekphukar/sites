# Client Delivery Control Room — Obsidian Vault Starter

A self-contained starter vault for solo freelancers and small service businesses. Track a request from agreed scope to delivery and handoff, without storing real personal data in the example. This is a manual workflow, not live client communication, billing, legal approval, or automated task synchronization.

## Install
1. Download this entire folder, preserving subfolders. Open it as a vault in Obsidian.
2. Open `00 Home.md`. Enable the built-in Templates plugin if desired and choose `Templates` as its folder.
3. Duplicate `Templates/Project Record.md` into `Projects` for every new project; give it an internal ID, not a full customer name.
4. Duplicate `Templates/QA and Handoff.md` into `Projects` when ready to validate delivery. Link it from the project record.
5. Keep the scope, change evidence, actual due date, limitations and proof links current. Review all open projects weekly.
6. The included project and handoff records are explicitly fictional examples. Archive or remove them in your private copy before using real client identifiers.
7. Core Markdown links, properties and callouts work without third-party plugins; Mermaid renders in supported Obsidian builds but was not visually tested.

Do not share private vaults, secrets, access credentials, customer contact records or regulated information. Store only approved references and minimal fields. Do not mark payment as received or final acceptance as confirmed unless actual evidence exists.

## Workflow diagram
```mermaid
flowchart LR
  A[Qualified request] --> B[Agreed scope]
  B --> C[Build and test]
  C --> D{Evidence meets criteria?}
  D -- No --> C
  D -- Yes --> E[Handoff requested]
  E --> F{Owner acceptance received?}
  F -- No --> E
  F -- Yes --> G[Archive evidence]
```

Accessible text: qualify, agree scope, build/test, resolve failures, hand off, wait for owner approval, archive evidence.
