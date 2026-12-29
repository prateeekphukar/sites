# Solid Color Text Contrast Check

**Buyer/use case:** A designer, website author or small business wants a quick screening of text color against a single solid background before doing full accessibility QA.

![Contrast workflow](diagram.svg)

```sh
node run.mjs contrast-check contrast-check/sample.json
```

## Input

- `foreground` and `background`: opaque sRGB hexadecimal colors in #RGB or #RRGGBB form.
- Example: #1d3557 foreground and #f7f4ef background.

## Output and checks

Compute relative luminance using normalized sRGB channels, linearization breakpoint 0.04045 and coefficients 0.2126, 0.7152, 0.0722; then calculate brighter-plus-0.05 divided by darker-plus-0.05. Output the unrounded ratio (for thresholds) and a five-decimal display. Threshold booleans use AA 4.5:1 regular text / 3:1 large text and AAA 7:1 regular text / 4.5:1 large text. A display-rounded value does not change a threshold. Black/white is 21:1; #777 on #fff is about 4.478:1 and fails AA regular text. Reference: [WCAG 2.2 SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [SC 1.4.6](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html).

**Limitations:** Solid opaque colors only; alpha, full CSS color names, gradients, image backgrounds, actual text size, rendered pixels, focus indicators, non-text controls and full-site compliance are not evaluated. This is not an accessibility certification. Verify the font size/weight and actual rendered page.
