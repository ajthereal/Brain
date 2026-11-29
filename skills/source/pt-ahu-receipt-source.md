---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the pt-ahu-receipt skill instructions"
aliases: []
links: ["[[pt-ahu-receipt]]"]
---
# Pt ahu receipt (source backup)

> Verbatim backup of the pt-ahu-receipt skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "pt-ahu-receipt"
description: "Use when AJ sends a receipt photo (or several) for PT Alvacy Hana Utama / PT AHU: classify it, file it in Drive PT_Receipts, and log it in the PT accounting sheet."
---

# PT AHU receipt filing

Handle receipts end to end without asking AJ to fill anything in. This is separate from YNAB: never write PT receipts to YNAB.

## Where receipts come from
- **Main route: Drive inbox.** AJ shares receipt photos/PDFs from his phone into the Drive folder `PT_Receipts/_Inbox` (id 1kyGPnGA4hWclecoLzW5BuDCD6zwdYUc2). A nightly scheduled task processes it; AJ can also say "process the inbox" any time.
- **Photo sent in chat** (often with no text, or just "PT"). The Drive connector cannot upload a chat photo (the base64 is too large to pass), so: read it, log the row as below with File_URL left empty, and tell AJ in one line to also drop the photo into `_Inbox` so it gets linked. When that file later appears in the inbox, match it to the existing row (same date + amount) and fill File_URL instead of adding a new row.

## 1. Read each receipt
Inbox: Google Drive search_files `parentId = '1kyGPnGA4hWclecoLzW5BuDCD6zwdYUc2'`. For each file use read_file_content (works for jpg, png and pdf; returns OCR text). From the text (or the chat image) get: date (YYYY-MM-DD), total paid (IDR, integer, no separators), merchant, and what it was for. If the date is missing use the file's createdTime (or today) in Asia/Jakarta.

## Toll and parking: e-toll card top-ups, not statements
Toll and parking are booked from the myBCA "Fleet Top Up" emails for e-toll/Flazz card **[redacted] (…9800)**, the operational car's card (used for toll and parking; all trips on it are business, incl. Bandung). Book ONE row per month: category Toll_Parking_Expense, amount = sum of that month's top-ups to …9800, date = last day of the month, desc "Toll & parking – e-toll …9800 top-ups <Mon YYYY> (<n>×)".
- Do NOT book toll statement totals as well (that would double count). A Travoy "Rekapitulasi Transaksi Toll" PDF is supporting evidence only: file it in that month's folder as `TOLL_<YYYY-MM>_statement.pdf` and put its link in the month's top-up row (File_URL) if that row has none.
- Never book top-ups of Flazz card …0787 (AJ's wife's card) as PT expenses.

## 2. Pick the category (use exactly these names)
- Meeting_Expense: restaurants, cafes, food/drinks with clients or team, event/class tickets, meeting room rental. Desc "Team meeting expense" when it is a large group meal (roughly > Rp 300.000) or AJ says team; otherwise "Meeting expense".
- Toll_Parking_Expense: toll, parking (paper parking tickets paid in cash/QR still go here as individual rows).
- Fuel_Expense: SPBU, Pertamina, Shell, BP, Vivo.
- Vehicle_Maintenance_Expense: service, oil change, tyres, car wash, car parts.
- Internet_Utilities_Expense: internet, phone, mobile data.
- Office_Expense: electricity (PLN), stationery, materai, printing, office supplies.
- Bank_Fee_Expense: bank admin or transfer fees.
- Other_Expense: shipping/courier and anything else.
If AJ adds a note ("meeting with Ully", "toll to Serpong"), use it in the description. If you genuinely cannot tell whether it is a business expense or which category fits, leave the file in _Inbox and ask ONE short question; otherwise decide.

## 3. File it in Drive
Folder tree: PT_Receipts (1YIg55oJA02UEo6bM8oTje3eoLtS2MpeM) / YYYY (2026 = 15E8CSNyTsSCkaleJ0EttY3ZdLetUFiUt) / MM.
- Find the month folder with search_files: `parentId = '<year folder id>' and title = 'MM' and mimeType = 'application/vnd.google-apps.folder'`. If it does not exist, create it (create_file, contentMimeType application/vnd.google-apps.folder, parentId = year folder). For a new year, create the year folder under PT_Receipts first.
- Generate a UUID v4 for the transaction (Bash: `python3 -c "import uuid;print(uuid.uuid4())"`).
- Rename and move the inbox file with update_file: title `EXP_<uuid>_<short_desc_snake_case>.<ext>`, parentId = month folder. File_URL = https://drive.google.com/file/d/<fileId>/view?usp=drivesdk.

## 4. Log it in the sheet
Spreadsheet PT_Accounting_System_2026 (1JQR9kELb_4oQfgpSw1luZoKNYp7QvM--TVEtoJqehvg), tab `Transactions`, columns A–M:
ID | Date | Type | Category | Gross | Withholding | Net | Method | Desc | File_URL | Month | Year | Created_At
Append one row with Google Sheets append_values (range `Transactions!A:M`, user-entered): uuid | date | EXPENSE | category | amount | 0 | amount | Personal_Card | description | File_URL | month number without leading zero | year | now in Asia/Jakarta as M/D/YYYY H:MM:SS.
Method is Personal_Card unless AJ says it was paid from the PT BCA account (then Bank_PT).
Before appending, check Transactions for a row with the same date and amount and a similar description: if it has no File_URL, fill its File_URL (update_values on column J) instead of adding a row; if it already has one, skip it and mention it as a possible duplicate.

## 5. Confirm in one line
Example: "✅ Meeting expense · Rp 116.600 · 26 Feb · filed in 2026/02." For several receipts, one line each. Do not explain the steps.
``````
