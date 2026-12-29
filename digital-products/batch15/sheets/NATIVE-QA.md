# Native Google Sheets synthetic QA

Exact source: `event-confirmed-meal-count-reconcile.xlsx`, SHA-256 `1057437413c6e4bbe390ed81c23ae38fbbced3d68cea041a881cd1ffb96ff8fc`. Converted a private synthetic copy to native Sheets, preserving three tabs, one chart, and 28 conditional formatting rules. Native visual rendering not verified.

| Test | Dashboard C6:C10 (confirmed choices, held guest rows, known order categories, matched order rows, held order rows) | Evidence |
|---|---|---|
| Baseline | 3,4,4,0,4 | Option A expected/recorded 2/2, B 1/0, C and D 0/blank. Order C lacks administrative ID but K16=1 as known category, held. |
| F10 Pending → None | 3,3,4,1,3 | I10 No meal recorded, J14 Order matched; no guess at pending choice. |
| G15 0 → blank | 3,4,4,0,4 | I15 Held invalid order quantity; Option B chart recorded count blank rather than zero. |
| Restoration | 3,4,4,0,4 | F10 Pending, G15 0 restored; baseline chart source and order outcomes restored. |

Tracker row 205 calculated cells I:K remain entirely blank. Private QA copy has synthetic aliases only. Formula/result and native chart structure proof, not proof of native visual display, catering accuracy or actual event data.

## Peer review allocation

Exact source SHA-256 `f946d10d3a67809f208ac4872c8bb3d4659d94e37c4c1ec624aa514ba815a2e5`. Native private synthetic conversion has three tabs, one chart, 42 conditional rules. Baseline Dashboard C6:C13 [3,3,7,2,1,1,1,1]; P1 outgoing/incoming 2/1, P2 1/1, P3 0/1. Clear Tracker A11 (first directed pair) only: held pair, dashboard [3,2,8,0,3,1,2,2], P1 unfilled outgoing 1, P2 unfilled incoming 1. Restore A11 P1, exact baseline returns. P5 known roster alias with missing administrative record remains held; row205 calculated outputs are blank. No model grades or actual student data, no native visual proof.

## Preview check

All six source dashboard PNGs rendered directly from exact XLSX inputs and visually compared with source sample cache values. No native visual rendering claimed. Counts are typed: always filter Tracker input-review held states as well as Dashboard KPI totals; unknown/missing record type is held but not necessarily in a typed guest/order subtotal.

## Independent LibreOffice engine

Exact original entitlement source SHA-256 `9fd6c0d927be6bb8692fe7285e02e98bf8cc95728db4f179804f3fe74f78a585`. Independent Calc output SHA-256 `343075782cdb4c5caa5aad5b3abcf117c00819e3dd4cd74a506f48098cd259c7`: all 817 formula values compared to source caches and matched. Peer allocation Calc was stopped after resource exhaustion, no claim of Calc success; exact native test above.
