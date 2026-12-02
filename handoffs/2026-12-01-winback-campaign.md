# Nutrition Hub win-back campaign — December 1, 2026

Live page: https://nutritionhub101.com/comeback/

## Completed
Duplicated live /offer/ layout/styles and GHL form. Added We miss you! and $3 Off Your Next Drink. Original page/workflow untouched. Original fields and SMS consent wording preserved verbatim.

Mobile checks at 390×844 and 375×667: form first, Submit bottom about 636px, fully visible without scrolling.

Fresh headed browser load with no clicks recorded Meta PageView for 915336731481586, response HTTP 200. It fires from the GHL embedded form, as on the source page. Existing explicit opt-out remains respected. Headless captures loaded pixel scripts but did not emit the event; headed verification confirmed actual event transmission.

## Go High Level
Location: Nutrition Hub (HJl01216dIdKMhk1SSn1).
Form: NH Win-back — $3 Next Drink Claim (JUeJ7frjIgcMZ2wYAXvU).
Workflow: NH Win-back $3 — Next Drink Coupon SMS (14d4a358-23d9-496d-bd53-477899edcca3), published and saved.
https://app.gohighlevel.com/v2/location/HJl01216dIdKMhk1SSn1/automation/workflow/14d4a358-23d9-496d-bd53-477899edcca3

Leads enter GHL Contacts and this dedicated form submission history. Consenting claims enter the dedicated workflow; separation is by form/workflow, no new tag.
Trigger restricted to new form and Terms and Conditions Yes. Guard excludes SMS DND and requires empty contact.nh_winback_coupon_code. Re-entry disabled, multiple opportunities disabled. Removed inherited first-visit tag restriction so returning customers qualify.
Coupon code: NHBACK3-{{contact.id}} stored in contact.nh_winback_coupon_code. Expiry uses Current Date + 30 calendar days, America/Chicago, stored in contact.nh_winback_expires_at via {{math_operation.1.result}}. Repeat claims do not reset it.

SMS:
Nutrition Hub: We miss you! Here is $3 off your NEXT drink. Coupon: {{contact.nh_winback_coupon_code}}. Expires {{contact.nh_winback_expires_at}} (30 days after claim). One coupon per customer; one use. Show this text before paying. Reply STOP to opt out or HELP for help.

Contact note tells staff to verify eligibility/expiry and prior redemption and record NH WINBACK REDEEMED with code/date/receipt/staff. One-time issuance is automated; actual redemption is staff-verified.

## Deployment
Registered repo /Users/apple/GTM-Workspace/nutritionhub-home-copy, branch codex/homepage-ten-visits. Code commit 00f8227 pushed. Registry commit 41315b4 pushed on GTM-Workspace ops/monitoring-and-state. Shipped comeback/index.html and comeback/tracking-consent.js only through deploy.py nh-home-copy --go. No service restart.

Raw final verification excerpts:
PASS homepage-copy-only
PASS winback-page
3/3 shipped files match deployed tag 00f8227e
OK homepage HTTP 200
OK live ten-visit copy COPY_OK
OK winback offer page HTTP 200
SUMMARY PASS nh-home-copy 0 fail, 0 warn

## Pending / next session
No real contact was submitted or test SMS sent. Handset delivery and the exact rendered date format remain unverified. Ronnie can make one consented claim to check receipt, populated coupon code, expiry 30 days out, and correct workflow history; do not test with customer records. Do not reissue a claim by clearing coupon fields without explicit authorization. Use the original coupon on repeats.

## Follow-up: invisible consent checkmark fixed
Ronnie reported receiving the test SMS but not seeing a tick after selecting consent. Reproduced: accessibility checked=true while screenshot showed a blank box. Native GHL checkbox computed appearance was none. Fixed only the win-back form HTML style through GHL editor, saved and verified live. Consent wording, required field, workflow gate unchanged. Original first-drink form untouched.

Replaced the existing checkbox accent rule with:
```css
#_builder-form input[type=checkbox]{appearance:auto!important;-webkit-appearance:checkbox!important;accent-color:#303b34!important;cursor:pointer}
#_builder-form input[type=checkbox]::before,#_builder-form input[type=checkbox]::after{content:none!important}
```

Live verification: selecting checkbox produces checked=true with a visible white tick on dark green. Unselecting and clicking Submit with no contact data shows "Please accept the terms and conditions" plus required phone/email messages. No contact submission or SMS sent by agent. Final DOM readback:
{ appearance: 'checkbox', checked: false, required: 'true' }
Workflow readback: Terms and Conditions is Yes; workflow Published.

Ronnie has confirmed handset SMS receipt. Exact SMS wording/expiry as received remains to be checked. Temporary viewport override reset; no new mobile-layout claim for this follow-up. GHL-only style change required no VPS deployment.
