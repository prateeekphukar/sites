# Peedeefff salon portfolio

The root directory searches 915 independent business previews. Each existing business URL now serves one HTML document, including its language selector, contact and appointment modes, rating, profile links and directions. Share the business URL with #model, #visit, #book or #contact. The old booking*.html, es.html and fr.html files are retired. Update any links to those files.

These previews are independent of the listed businesses. Keep noindex and the disclosure until an owner has approved the site and verified the listing, phone, service information, rights to content, and booking links. Data comes from a dated public listing snapshot. A listed phone does not establish that WhatsApp is available. No appointments or payments are processed here.

Owners can claim a preview at `claim/` (source: `claim.py`), linked from the directory and every preview footer with the shop name and preview URL prefilled. Approved pricing (2026-12-31): Pilot Launch $149 setup + $29/month for the first 10 shops, Launch $249 + $29/month, Booking $399 + $49/month. The claim form only prepares a copyable message; it sends nothing and takes no payment until an agency inbox and payment link are configured.

## Build and test

Use Python 3.12 and npm. Run `python build.py`, then `python -m http.server 8000 -d _site`. The build stages pinned Three.js and Fontsource packages with lifecycle scripts disabled. Fonts, WebGL modules and licenses are hosted locally. The illustration remains when WebGL is unavailable or data saving is enabled. JavaScript enables language selection, form interaction and model rotation. Direct links work without scripts.

The build audits 917 documents and their local links. With Chrome installed it exercises 75 viewport and language combinations, simulates form responses offline and tests all four models. A push to main triggers the Pages workflow. The directory and the owner claim page are the only pages in addition to the 915 listings.

## Enable delivery for an approved business

By default forms.json is empty. A preview prepares a message on the device for the visitor to copy or open in their messaging app. No data is posted. A prepared draft and a copied message have separate labels and do not trigger the sent animation.

1. Obtain permission and the correct recipient from the owner. Create a dedicated [Formspree form](https://help.formspree.io/articles/building-your-form/building-an-html-form) and verify the destination inbox. Configure spam filtering, origin restrictions where available, and delivery alerts. Review limits, data retention and the business privacy notice.
2. Add one entry to forms.json. Replace the example values with the actual business slug, public form ID and approved HTTPS privacy URL. Never put a private API key, a password or recipient routing credentials in this public repository.

```json
{
  "example-business-slug": {
    "approved": true,
    "form_id": "abcdefgh",
    "privacy_url": "https://example.org/privacy"
  }
}
```

3. Rebuild. Unknown slugs, duplicate IDs and incomplete approvals fail the build. Each configured page adds a reply email field, the privacy link and a send button. The public form ID chooses the destination. Never route by visitor-supplied business or email fields.
4. Test a question and appointment request with synthetic data on an approved staging origin. Check the Formspree dashboard and the correct inbox, including reply-to. Confirm broken connections, spam filters and provider errors do not cause a false success. Then deploy. Remove the entry and redeploy to return to draft mode.

The client waits for a successful HTTP response with JSON `ok: true`. A green check confirms provider acceptance only. On validation failure or rejection, correct the highlighted details and retry. On a timeout, server error or unexpected response, delivery is uncertain. Input is retained and there is no automatic retry. No field values go to local storage. For a larger rollout, a managed endpoint with server-side slug-to-recipient routing, validation, rate limits, duplicate handling and delivery monitoring can replace individual form IDs.

## Shop profiles and sources

Each listing keeps one document. Use #story to link to its feature, review or first-visit introduction. The JSON records in profiles/ are keyed by the existing business slug. Keep source links attached to individual reviews, gallery pages and media. The display uses short positive selections rather than a complete review history. Review wording stays in the source language, including spelling and punctuation. General introductions describe a visit without claiming a founder, years in operation or specific staff credentials.

A gallery field opens the matching third-party profile with photos. A photo field refers to the public Facebook source, with a local preview in assets/work/ named for the listing number. Each preview shows the work and links to the original post. These photographs belong to their respective creators. Check reuse rights and customer consent before any commercial launch. Remove the local preview and its source field together if permission changes. Reels link out to Facebook. Availability of third-party content can change. No Facebook SDK or tracking pixel runs on these pages.

## Booking Desk test integration

Only the Elite Barbershop concept includes the **Try the calendar** link under Visit. It opens an isolated staging calendar in English or Spanish, with one sample service and email disabled. No contact form fields or selected cuts are forwarded. The original request, call, map and messaging options stay separate.

Use fictional details. The test tenant does not represent real hours, prices, staff or appointments. Do not reuse its URL for another shop. For an approved business, use its own published address and the HTML button from Booking Desk settings. Verify the business and location before distributing the page.
