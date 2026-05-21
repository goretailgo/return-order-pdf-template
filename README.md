# Return PO / Delivery Report Extended (GST)

Custom Odoo 19 Community module that replaces the standard delivery slip PDF with a full invoice-style layout for return pickings and regular deliveries.

## Features
- Centered company logo + title at the top
- Hides the default top-right address block on stock pickings
- Full company block: name, address, GSTIN/VAT, PAN, GST Treatment, phone, email, website
- Full vendor block: name, address, GSTIN/VAT, PAN, GST Treatment, phone, email
- Linked Purchase Order info: PO number, date, buyer, total, vendor reference
- Product lines with HSN/SAC code, demand, done qty, UoM, lot/serial, from/to
- Barcode of the picking name
- Signature blocks for Prepared By and Authorized Signature

## Compatibility
- Odoo 19.0 Community (self-hosted)

## Installation
1. Copy this folder into your custom addons path (e.g. `/opt/custom_addons/`)
2. Restart Odoo: `systemctl restart odoo`
3. In Odoo: Apps → Update Apps List → search "Return PO" → Install

## License
LGPL-3
