# Reliant Care Certificate Print Format

Production Frappe LMS Print Format implementing the supplied Reliant Care certificate design (HTML + CSS) for the built-in certificate workflow. It renders through Frappe's print/PDF pipeline; it does not create certificates itself.

## Files

| Path | Purpose |
|---|---|
| `lms/lms/print_format/reliant_care_certificate/reliant_care_certificate.json` | Standard `Print Format` for `LMS Certificate`, file-based Jinja template, `pdf_generator: PlutoPrint`, A4 landscape, zero margins. |
| `lms/lms/print_format/reliant_care_certificate/reliant_care_certificate.html` | Jinja2 template with the supplied certificate markup and CSS embedded. |
| `lms/public/images/reliant-care-logo.png` | Supplied Reliant Care mark (original 73 × 52 px RGBA PNG, unchanged). |
| `lms/lms/print_format/reliant_care_certificate/README.md` | This document. |

The previous Playfair Display / Cormorant Garamond font files are no longer required because the supplied design uses Arial/Helvetica.

## Field mapping

| Certificate element | Source | Notes |
|---|---|---|
| Learner name | `doc.member_name` | Fetched from `member.full_name`; falls back to `User.full_name` lookup, then `doc.member`, then `Employee Name` (matching the supplied template default). HTML-escaped. |
| Course title | `doc.course_title` | Fetched from `course.title`; falls back to `LMS Course.title` lookup, then `doc.course`, then `Course Name`. HTML-escaped. |
| Date issued / Completion date | `doc.issue_date` | Formatted in UK long style (`d MMMM yyyy`, e.g. `15 August 2025`). `LMS Certificate` has no separate completion-date field; the built-in workflow sets `issue_date` when the certificate is issued/claimed. Both displayed dates use this value. |
| Certificate ID | `doc.name` | Actual unique `LMS Certificate` document name (hash autoname). Never a date. HTML-escaped. |
| Company name, address, headings, labels | Fixed template text | `Reliant Care LTD`, `226A Imperial Drive, Rayners Lane, Harrow, HA2 7HJ`, and the supplied certificate wording. |
| Logo | `/assets/lms/images/reliant-care-logo.png` | Existing Reliant Care mark in the app's public assets. The supplied HTML referenced `/assets/rcl-navlogo.webp`; the app already ships the same mark as `reliant-care-logo.png`, so the template uses that served path. |
| Expiry, batch, evaluator | Not displayed | `expiry_date`, `batch_name`, `batch_title`, `evaluator`, `evaluator_name` are optional and safe when absent. |
| Custom uploaded certificate | Not used by this template | If `custom_certificate_file` is set, the built-in `download_certificate` API streams that private PDF instead of this template. |
| QR / verification text | Intentionally omitted | The supplied template has no QR/verification block, and no genuine public verification URL/endpoint was available. |

## Implementation notes

The supplied `certificate.html` and `certificate.css` were implemented as a self-contained Frappe print format rather than linked as external assets. The certificate content follows the supplied template, while the background, borders and both corner shapes follow the supplied reference image:

- **Background and borders (from reference):** warm cream page background (`#fdfaf3`); outer navy rounded frame inset `8mm` (`0.45mm` line, `5mm` radius); inner light-blue rounded frame inset `10.5mm` (`0.25mm` line, `3.5mm` radius).
- **Corner shapes (from reference):**
  - Top-right: light blue (`#d7e3eb`) `46 × 40mm` rounded block with a coral (`#dd827a`) `22 × 25mm` block overlapping it, anchored inside the outer frame.
  - Bottom-left: light blue `46 × 56mm` rounded block with a coral `19 × 24mm` block overlapping it, anchored inside the outer frame.
  - Inner radii: `6mm` for the light blue blocks and `4.5mm` for the coral blocks; outer radii match the `5mm` frame. No watermark or old angular ribbons are used.
- **Layering:** inner frame `z-index: 0`, corner shapes `1`, certificate content `2`, outer frame `3` (PlutoPrint paints negative z-indexes incorrectly).
- **Embedded CSS:** the stylesheet is embedded in the print format so PDF generation does not depend on an external stylesheet fetch. Frappe's `.print-format` wrapper is styled as the page container, with A4 landscape `@page` / print sizing.
- **PlutoPrint-compatible rendering:**
  - `display: grid` in three places (`.certificate-title`, `.certificate-meta__date`, `.title-divider__star`) was replaced with equivalent flex layouts. Frappe's PlutoPrint renderer refuses CSS grid and falls back to Chromium.
  - CSS gradients are not rendered by PlutoPrint `0.24.0`; the title-divider fades and course pill gradient are rendered as inline SVG (with solid colour fallbacks for browsers/other renderers). The background is solid cream as in the reference.
- **Footer legibility:** content padding is `16mm 22mm 14mm` and the footer starts at `10mm`, placing the signature block at ~32mm from the left — clear of the coral corner block and over the light-blue block as in the reference.
- **Long values:** print font-size tiers for learner names and course titles keep long names/titles on one A4 page without clipping or colliding with the footer. Normal-length values use the supplied print sizes (40pt name, 29pt course title). Browser screen sizes still use the supplied `clamp()` rules and mobile layout.
- **CSS custom properties:** the supplied `:root` colour variables were replaced with their literal values for reliable rendering in PlutoPrint.
- **Fonts:** Arial / Helvetica (with sans-serif fallback) as supplied; no custom `@font-face` files are required.

## Installation and configuration

1. Deploy the app files above to the bench (`apps/lms/...`) or deploy a new image containing them.
2. Confirm the static asset is reachable under `/assets/lms/...`. Standard bench installs have a symlink equivalent to:
   ```bash
   ls -l sites/assets/lms   # should point at apps/lms/lms/public
   ```
   The logo is a plain static file, so no Vite build is required for it.
3. Sync standard documents and clear cache:
   ```bash
   bench --site <site> migrate
   bench --site <site> clear-cache
   ```
   `bench migrate` imports `Reliant Care Certificate` from the app's `print_format/reliant_care_certificate` folder because the Print Format is `standard: Yes` and lives in the `LMS` module.
4. Make it the default for new certificates. Either use Desk → Customize Form → `LMS Certificate` → Default Print Format = `Reliant Care Certificate`, or run:
   ```bash
   bench --site <site> execute frappe.make_property_setter --kwargs '{"doctype":"LMS Certificate","fieldname":null,"property":"default_print_format","value":"Reliant Care Certificate","property_type":"Data","for_doctype":true}'
   ```
   This is the same Property Setter (`LMS Certificate-main-default_print_format`) that `create_certificate()` reads through `get_default_certificate_template()`. Without it, `create_certificate()` uses the first Print Format for `LMS Certificate`, so configure it explicitly. Existing certificates keep their stored `template`; update those rows if they should switch to this format.
5. Confirm the format uses `PlutoPrint` (the format JSON already sets `pdf_generator: PlutoPrint`). The template was tested with Frappe `17.0.0-dev` and `PlutoPrint 0.24.0`. `wkhtmltopdf` is not a supported target.

## PDF generation and download

- Learner UI / built-in workflow: complete the course, claim the certificate through the existing Get Certificate flow, then Download Certificate. The built-in `download_certificate` API redirects through `/certificate?certificate_id=<CERT_NAME>` to:
  ```text
  /api/method/frappe.utils.print_format.download_pdf?doctype=LMS+Certificate&name=<CERT_NAME>&format=Reliant+Care+Certificate&no_letterhead=1
  ```
- Direct authenticated URL:
  ```text
  /api/method/frappe.utils.print_format.download_pdf?doctype=LMS%20Certificate&name=<CERT_NAME>&format=Reliant%20Care%20Certificate&no_letterhead=1
  ```
  Normal Frappe print permission checks apply; a learner can download their own certificate.
- Server-side:
  ```python
  pdf = frappe.get_print(
      "LMS Certificate",
      cert_name,
      print_format="Reliant Care Certificate",
      as_pdf=True,
      no_letterhead=1,
  )
  ```
  For attaching a printed copy, `frappe.utils.print_format.attach_pdf` accepts the same `format` argument.

## Certificate creation and automation boundary

This change only adds the visual template. Certificate creation remains the built-in LMS flow:

- `create_certificate(course)` issues/claims the certificate for the logged-in learner when enrollment exists, `enable_certification=1`, `evaluation=0`, the paid certificate (if any) is purchased, and progress is 100.
- Duplicate protection is built in: a second claim returns the existing certificate instead of creating another.
- Evaluator/staff issuance uses the existing LMS Certificate form/APIs.
- No browser JavaScript, parallel certificate DocType, or automatic-issuance hook was added. If automatic issuance on course completion is required later, implement it in server-side LMS code using the existing workflow and keep the same duplicate checks.

## Verification performed in the actual Frappe environment

Rendered with `frappe.get_print(..., print_format="Reliant Care Certificate", as_pdf=True, no_letterhead=1)` against the local Frappe QA site (PlutoPrint `0.24.0`), inspecting PDF page count/size, extracted text and rasterized previews.

| Test | Result |
|---|---|
| Baseline review certificate | 1 page, A4 landscape (841.9 × 595.3 pt); cream background, inset navy/light-blue borders, top-right and bottom-left blue/coral corner shapes, header logo/name/address, certificate ID and date, divider, learner name, course pill, footer signature/date all rendered. |
| Long learner names (55, 110 chars) | 1 page; adaptive tiers keep the name and course pill clear of the footer; no clipping. |
| Long course title (131 chars) | 1 page; wraps inside the course pill at the compact tier; no clipping or footer collision. |
| Long name + long title together | 1 page; no clipping or footer collision. |
| Special characters / HTML-like input | Literal escaped text (`<script>`, `&`, quotes, apostrophes) rendered; no markup injection or script execution. |
| Missing optional values / blank fallbacks | 1 page; supplied defaults (`Employee Name`, `Course Name`, `DD Month YYYY`, `RC-XXXX-XXXX`) render when values are blank; optional expiry/batch/evaluator fields absent without `None`. |
| Unbroken long strings (90/120 chars) | 1 page; wraps inside the certificate without overflowing the page. |
| Unicode name | Latin extended characters rendered; CJK glyphs are not available in the QA container (see limitations). |
| Built-in creation/download chain | With default set to `Reliant Care Certificate`: `create_certificate` created a certificate with that template and today's `issue_date`; second call returned the same certificate; `download_certificate` → `/certificate` → `download_pdf` returned a valid 1-page PDF containing the learner, course, date and actual certificate ID. Test records and default setting were restored afterwards. |
| Hosted asset | `/assets/lms/images/reliant-care-logo.png` returned HTTP 200 in the QA site. |

## Known limitations and assumptions

- **Logo resolution:** the supplied logo is only 73 × 52 px. At the template's 27 mm print width it prints at roughly 68 DPI and looks soft/pixelated at print size. Replace `lms/public/images/reliant-care-logo.png` with a high-resolution (at least ~343 px wide for 300 DPI at 29 mm) or vector export of the same mark; do not crop it from the reference artwork.
- **Completion date semantics:** the certificate displays `issue_date` for both “Date issued” and “Completion date” because `LMS Certificate` has no separate completion-date field and the built-in template treats `issue_date` as the certificate/completion date. If historic certificates must show a different completion date, populate `issue_date` accordingly before printing or add a dedicated field in a separate schema change.
- **CJK names:** Latin extended characters were verified. CJK characters require a CJK fallback font on the server; the QA container had none, so CJK glyphs are not verified and would render as missing glyphs there.
- **Renderer scope:** only PlutoPrint was verified. CSS gradients/clip-path are replaced with SVG because PlutoPrint does not render them; Chromium/other renderers were not the production target and wkhtmltopdf is not supported.
- **Default not changed by code:** no patch was added to force the default on existing sites; configure the Property Setter as above. The QA site was left with the format installed and the original default (`Certificate`) restored.
- **No verification service:** QR/verification wording is intentionally absent; add it only if a real verification URL is implemented.
