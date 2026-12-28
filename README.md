# Peedeefff salon website concepts

915 standalone mobile-responsive portfolio concepts from the supplied public listing snapshot. Each has a unique slug, page-specific typography/color treatment and an illustrated design. RGV, Natural Nails Longview and Jen’s Nails Yuma have bespoke editorial layouts and linked sources. Other pages use six shared layout systems with generated emblems, colors and listing summaries. Maps use the supplied coordinates and load from Google. RGV optionally loads locally hosted Three.js with a CSS fallback. These are not official business websites: no bookings, payments, business email lists, copied media, or form submissions. The Google rating and address come from the provided workbook; individual Facebook videos, service menus, hours and testimonial text were not independently verified. Link to source profiles to see original public material. Obtain business permission before copying or embedding media or publishing approved operational sites.

Build locally with Python 3.12: `python build.py`. Pages are generated in `_site/`. GitHub Pages deploys via the supplied workflow; select GitHub Actions under Settings > Pages if Pages cannot be enabled automatically. No paid APIs.

## Language versions

Each original URL remains the English version. Static sibling files es.html and (in Louisiana and Maine) fr.html work without scripts. The language menu prioritizes Spanish for explicitly Spanish or Dominican branding. Translations describe the preview, without implying staff fluency. Three additional editorial layouts cover Barber Kings Brownsville, Classic Cuts Las Cruces and Dinos Greenville, with linked review sources. The build checks translated pages, and Chrome samples each layout and language at four widths. External embeds are excluded from offline checks.

## Appointment requests and media

Each localized homepage has a matching booking page and contact form. The visitor reviews and sends a draft in their own app. The site does not reserve time slots, collect submissions or send messages automatically. WhatsApp links use listed phone numbers with an explicit availability caveat. Where no number is supplied, use the copy and Messenger option. External providers and feedback are linked to their source. Positive review excerpts or summaries are selected only for businesses with documented material.

Run with Python 3.12, Pillow, DejaVu fonts and FFmpeg with libx264. The GitHub Actions build installs pinned Pillow and imageio-ffmpeg versions to render original silent nine-second MP4s from listing details. Keep the generation code and source data for future builds. Facebook embeds remain third-party media. They can disappear independently of the generated videos. Run python build.py to check local navigation, render the media and test representative responsive layouts and draft interactions when Chrome is available.

## Icons and 3D

The build uses npm with lifecycle scripts disabled to stage Three.js 0.188.0 and its MIT license in the published assets. It uses procedural models, local materials, studio lighting and a capped device pixel ratio. Drag the object or use the Rotate 3D button. With reduced motion the rotation steps are immediate. The site retains static artwork without WebGL or when data saving is enabled. No customer information is passed to a 3D service.

Design references include the [salon design guide](https://github.com/liyupi/awesome-vibe-coding-websites/tree/main/templates/hair-salon-and-barbershop-website), [VibeFather](https://github.com/liyupi/vibefather), [Three.js lighting](https://github.com/CloudAI-X/threejs-skills) and [WebGL Pro Max](https://github.com/deveshpunjabi/webgl-pro-max). Icons and geometry are original. No commercial template assets are bundled.
