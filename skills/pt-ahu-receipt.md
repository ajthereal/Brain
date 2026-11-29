---
type: playbook
status: active
updated: 2026-11-29
summary: "Files PT AHU receipt photos in Drive PT_Receipts and logs each one in the PT accounting sheet."
aliases: []
links: ["[[hq]]", "[[tools]]", "[[pt-ahu-receipt-source]]"]
---
# Pt ahu receipt

> Files PT AHU receipt photos in Drive PT_Receipts and logs each one in the PT accounting sheet.
> Backup of the full instructions: [[pt-ahu-receipt-source]]

## Now
Triggers when AJ sends a receipt photo or several for PT Alvacy Hana Utama (PT AHU), or says "process the inbox". A nightly scheduled task also processes the Drive inbox. Replies with one confirmation line per receipt.

## Detail
- Reads the Drive folder PT_Receipts/_Inbox (id 1kyGPnGA4hWclecoLzW5BuDCD6zwdYUc2) and files into PT_Receipts / year / month (PT_Receipts id 1YIg55oJA02UEo6bM8oTje3eoLtS2MpeM).
- Logs to the Google Sheet PT_Accounting_System_2026 (id 1JQR9kELb_4oQfgpSw1luZoKNYp7QvM--TVEtoJqehvg), tab Transactions, columns A to M, using a fixed category list.
- Toll and parking are booked once a month from the e-toll card top-up emails, not from toll statements, to avoid double counting.
- Separate from YNAB: PT receipts never go to YNAB.
- Chat photos cannot be uploaded to Drive by the connector, so the row is logged without a file link and AJ is asked to drop the photo into _Inbox.
- Related notes: [[hq]], [[tools]]

## Log
- 2026-11-29 — added
