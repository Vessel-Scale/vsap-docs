---
tags:
  - settings
---

# PDF Report Settings

PDF output is configured through **web report templates** in **Assessments → Reports**. Open the intended template, choose its report settings, and configure the content and presentation used by the report.

## Choose the output method

- **Browser printing** is the default. Readers use Print or their browser’s Print command and choose Save as PDF.
- **AI PDF** requires an explicit opt-in in that report’s settings. Configure the available density and detail options, then generate a PDF from the report’s controls.

Check branding, cover sections, and table-of-contents options in the report template. Detailed contents subheadings can be enabled separately; readers can expand or collapse detailed entries when present.

## Check the assessment-specific result

Preview with the intended assessment and verify the organization’s identity, start and closing dates, saved notes, recommendations, and Plan of Action. Inspect the resulting PDF before distribution.

For client access, use **Account → Reports** and check the report entry for the specific assessment. A reusable template and a generated PDF are different: changing a template does not rewrite a PDF that has already been generated.

The legacy PDF template editor has been retired. Use [Web Reports](web-reports.md) for design and [PDF Reports](../assessments/pdf-reports.md) for generation and sharing.

## Enable AI PDF: on versus off

![AI PDF disabled with browser printing](../assets/screenshots/v279/ai-pdf-disabled.jpg)

**Enable AI PDF** changes the report’s **Print** button. On starts AI PDF generation in a new tab; off opens the browser print dialog. **Show Print Button** controls whether that button is visible. A reader can use the browser’s own Print command independently.

AI layout settings include Style Preset, Page Breaks, Frontmatter, Media Policy, Information Density, Response Detail and Custom Instructions. Save the template and assessment notes, generate a fresh PDF, then inspect it. Existing generated files remain snapshots. See [PDF Reports](../assessments/pdf-reports.md) for the complete generation and sharing workflow.

## AI layout options

| Setting | What to choose |
| --- | --- |
| Style Preset | The document’s visual style, such as Professional Clean. |
| Page Breaks | Start sections on separate pages or allow them to merge. Inspect the generated pagination. |
| Frontmatter | Use the static cover/contents template for exact layout, or choose the AI-enhanced version. |
| Media Policy | Restrict output to provided media or allow the offered decorative visuals. |
| Information Density | Spacious uses comfortable single-column layouts; Dense uses tighter spacing and columns where useful. Font size can adapt to fit the content. |
| Response Detail | All data keeps comprehensive responses/charts; AI summary produces a shorter account of key findings. |
| Custom Instructions | Add relevant layout guidance for the generated document, then review the output against the saved report. |

These controls are disabled while Enable AI PDF is off. Turning it on makes them available; save the template before generating the final document. AI layout settings do not replace the separate switches that decide whether text answers, unscored responses or evidence are included.
