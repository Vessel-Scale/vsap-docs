---
tags:
  - assessments
---

# PDF Reports

The reusable web report’s **Enable AI PDF** setting changes what its **Print** button does. Save assessment notes and scores before creating either output.

## AI PDF off: browser printing

With **Enable AI PDF** off, the report’s Print button opens the browser print dialog. Select **Save as PDF** or a printer. Check paper size, margins, backgrounds and page breaks in print preview. This uses the web report’s print layout without AI generation. The Print button itself can be hidden by **Show Print Button**; the browser’s own Print command remains available.

## AI PDF on: generated document

![AI PDF enabled with layout controls](../assets/screenshots/v279/ai-pdf-enabled.jpg)

With **Enable AI PDF** on, the report’s **PDF** button starts an AI-designed PDF in a new tab. Allow the tab and wait for completion. The saved report supplies the content; template settings guide layout, density and response detail. Review the finished document before downloading or sharing it.

If generation fails, review the displayed error and retry from the saved report. Do not assume a pending or failed job produced a usable document. You can still use the browser’s own Print command for ordinary printing.

## Configure the generated PDF

Administrators open the intended template in **Assessments → Reports** and configure **AI PDF Report**. Controls include **Style Preset**, **Page Breaks**, **Frontmatter**, **Media Policy**, **Information Density**, **Response Detail** and **Custom Instructions**. These shape the generated document; always inspect the result.

Content switches such as **Show text responses**, **Include Unscored Question Responses** and **Show Evidence** also determine what the report can include. Text answers and non-text unscored answers have separate switches. Review them before including response-level information in a client report.

## Save, regenerate and share

A generated PDF is a stored snapshot. Editing notes, assessor scores, response inclusion or a report template does not rewrite the old file. Save the changes, generate a new PDF and select the intended output in **Share Report**. Check its date and content before copying the link or downloading.

Disabling AI PDF changes future Print behavior; it is not a way to revise a PDF already shared. Review the available PDF entries and access controls separately.

[Report Builder](report-builder.md) · [PDF settings](../settings/pdf-reports.md) · [Share the results](../getting-started/workflow/step-5-provide-results.md)
