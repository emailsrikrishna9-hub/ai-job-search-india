# Template: india-one-page

- **Type:** CV
- **Source extension:** .html
- **Engine/toolchain:** Chrome, Edge or Chromium (headless print)
- **Page limit:** 1 page(s)
- **Fonts:** Arial (system font, Helvetica fallback)
- **Compile command:** `python3 ../tools/html_to_pdf.py <file>.html`

## Style rules
- Single column, no tables, icons or images, so applicant tracking systems read it in order.
- Dates as `Aug 2024 to Oct 2024`, never with an en dash.
- Put the number first in each bullet, then how it was done. Leave out photo, date of birth, parents' names and marital status.

## Known pitfalls
- Escape `&` as `&amp;` and `<` as `&lt;`.
- If it spills to page 2, cut the least relevant bullet. Do not shrink the font below 9pt.
