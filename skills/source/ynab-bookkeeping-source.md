---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the ynab-bookkeeping skill instructions"
aliases: []
links: ["[[ynab-bookkeeping]]"]
---
# Ynab bookkeeping (source backup)

> Verbatim backup of the ynab-bookkeeping skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "ynab-bookkeeping"
description: "Use for any YNAB work for AJ: recording or checking transactions, nightly bank-email reconciliation, categorizing, fixing Ready to Assign, or answering budget questions."
---

# AJ's YNAB bookkeeping rules

Tools: the YNAB custom connector (ynab_* tools) + Gmail. Plan: **AJ Cynthia Dream Life** (id 1197c90a-cc5a-49c9-b859-2fe1e5cb500e, IDR). Amounts in tools are in rupiah; spending is negative.

## Golden rules
1. **Never write without AJ's OK.** Propose a list first; write only after he says ok/go.
2. Every transaction I create gets an `import_id` (max 36 chars) like `AJ:<TYPE>:<YYYYMMDD>` or `BCA:<ref>` so re-runs never duplicate.
3. Only real transactions count. Never invent amounts; if unsure (account, date, purpose), ask.
4. After any batch, re-check `ynab_month_summary` and report Ready to Assign.

## Accounts and what they mean
| Account | Role | Notes |
|---|---|---|
| BCA PT AHU | Company, **off-budget** | Nu Skin bonuses land here (Leading Bonus ~7th, Building Bonus several times/month). No email alerts. |
| BCA Bersama (joint …7262) | Main household cash | myBCA emails: "Source of Fund 5390xxxx62" |
| BCA work (0699) | Work pass-through | Clients pay in; used to pay BCA Krisflyer for client purchases. myBCA emails: "8105xxxx99". Incoming money has no email. |
| Jenius AJ - Savings | Personal cash | Email alerts enabled from 13 Oct 2026. GoPay merchant payouts land here. |
| BCA Krisflyer AJ, UOB Privimiles, CIMB Platinum | AJ's cards | CIMB = only card used for gestun. |
| BCA Chinqie, Jenius CC Chinqie | Cynthia's cards | Purchases must be entered as purchases, not just the payment. |
| UOB Readycash | Line of credit | Paid manually whenever AJ chooses. **Never schedule automatic installments.** |
| KUR BCA, Loan Aih | Loans, off-budget | |

## Recording rules
- **PT AHU → personal account** = income. Budget side category **Inflow: Ready to Assign** (id 65908c26-d047-42eb-b37f-422a20594742). This was the cause of a −175M Ready to Assign once — always check it.
- **Transfers between accounts:** set `payee_id` to the destination account's `transfer_payee_id` (from ynab_list_accounts). Budget↔budget transfers need no category; budget→loan needs a category (e.g. KUR BCA).
- **KUR:** autodebit ~9,126,582 on the **16th** each month; if the 16th is Sat/Sun it is taken the Friday before. Category KUR BCA.
- **Gestun (GoPay merchant "Coach Ivan Jonathan"):** GoPay daily reports go to [redacted]. A payout is **real income only if** the gross is a multiple of 150,000 **and** the calendar has a "NEO Forum" event that day; that money is mostly spent on the cafe, so it can be left out. Everything else is gestun: record transfer CIMB Platinum → Jenius for the net payout, and the MDR fee as an expense in **Bank Admin**.
- **Client orders:** card purchases made for clients and the client's repayment both go to category **Client Orders** (id 25f1f3d0-f0c1-4555-9809-40a0b8890267); they should net to zero.
- **Cynthia's cards:** if only a payment shows, add the missing purchases (default category Household Needs if unknown) and ask.
- **ReadyCash disbursement:** transfer UOB Readycash → receiving account. Repayments only when AJ reports them.

## Nightly check (when run as a routine or asked)
1. Search Gmail since the last check: myBCA "Internet Transaction Journal" (bca@bca.co.id), BCA card alerts (kartukreditbca@bca.co.id), CIMB (CREDITCARD.NOTIFICATION@cimbniaga.co.id), UOB, Jenius (jenius_noreply@smbci.com), GoPay merchant reports.
2. Pull YNAB transactions for the same dates (`ynab_list_transactions`).
3. Match by amount + date (±2 days) + account. List only emails with **no** YNAB match, with a suggested payee and category.
4. Send AJ the short list; write only what he approves.
5. Ignore failed transactions and promotional emails.

## Monthly balance check
Ask AJ for the app balances of BCA Bersama, BCA work, Jenius, and card outstanding amounts; compare with ynab_list_accounts; investigate differences before adjusting.

## Blind spots (tell AJ, don't guess)
Incoming transfers (no bank emails), PT AHU activity, cash spending.
``````
