# VBA

VBA (Visual Basic for Applications) is the macro language built into Excel. This folder holds the VBA code for **Task 1: Time-Based Visibility & Sentiment Analysis**. It is the only task that needs VBA.

## What the VBA does
- Checks the current time when the workbook opens, and again on a timer.
- Shows the top 10 chart only between **9:00 AM and 5:00 PM**.
- Outside those hours, hides the chart and shows: *"Please open in working hours (9 am to 5 pm)."*
- Refreshes the dashboard data when the chart is shown.

## Files
Export each module as a `.bas` file (VBA editor: right-click the module → **Export File**).

| File | Purpose |
|---|---|
| `modTimeVisibility.bas` | Time check, then show or hide the chart and message |
| `modRefresh.bas` | Refreshes the data and recalculates the dashboard |
| `ThisWorkbook.cls` | `Workbook_Open` event that runs the check when the file opens |

*These files will appear here once the Task 1 dashboard is built.*

## How to use it
1. Open the Task 1 dashboard saved as **`.xlsm`**. A normal `.xlsx` file does not keep macros.
2. Click **Enable Content** when Excel shows the security warning.
3. The check runs on open. You can also run it from **Developer → Macros**, or from a button on the sheet.

## Add the code to a workbook by hand
1. Press **Alt + F11** to open the VBA editor.
2. Choose **File → Import File** and select the `.bas` file.
3. Paste the `Workbook_Open` code into the **ThisWorkbook** module.
4. Save as `.xlsm`.

## Requirements
- Desktop Excel on Windows or Mac. VBA does not run in Excel for the web or Google Sheets.
- The chart must be named exactly as the code expects (for example `Top10Chart`). Rename it through the chart's **Selection Pane** or Name Box.
- The time check uses your computer's clock and time zone.

## Testing
- Change your system clock to a time inside and outside working hours and confirm the chart and message switch.
- Check the edges: 8:59 AM, 9:00 AM, 4:59 PM and 5:00 PM.
- Confirm the chart updates after the data is refreshed.

## Security notes
- Never include passwords or API keys in VBA code.
- Only enable macros in files you trust.
