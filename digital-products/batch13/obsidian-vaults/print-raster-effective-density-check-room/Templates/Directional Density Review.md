---
kit_id: "print-raster-effective-density-check-room"
template_type: "directional-density-review"
status: draft
review_date:
tags:
  - template/print-raster-effective-density-check-room
---
# Directional Density Review

> [!info] Compute independent axis PPI and compare both raw values to supplied threshold.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Placement ID | Width inches | Height inches | Horizontal PPI | Vertical PPI | User threshold | State | Refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Verification gate
- [ ] Convert mm to inch by dividing by exact decimal 25.4; already inches unchanged.
- [ ] PPI x=pixel_width/width_in, y=pixel_height/height_in; no axis averaging and compare raw unrounded values >= threshold. Display rounding only.
- [ ] Both directions meet threshold for recorded match; any below means below. Held metrics null. No real print quality/production compliance or transformation advice.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Placement Requirement Register|Placement Requirement Register]]
- [[Templates/Observed Placement Metadata|Observed Placement Metadata]]
- [[Templates/Density Evidence Exceptions|Density Evidence Exceptions]]
- [[Home]]
