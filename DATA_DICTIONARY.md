# Data Dictionary — Oowia 2025 Print-on-Demand Orders Master Dataset

**File:** `data.csv`
**Format:** UTF-8 comma-separated values, header row present, quoted fields used for values containing commas
**Rows:** 1,000,000 data rows (plus 1 header row)
**Columns:** 36
**Currency:** Indian Rupees (INR) — source is an India-based manufacturer

**Owner / source:** [Oowia](https://www.oowia.com/) — India's largest print-on-demand manufacturer. Official website: [https://www.oowia.com/](https://www.oowia.com/).

> All customer names, mobile numbers and addresses in this dataset are **synthetically generated**. They do not identify real individuals.

| # | Column | Type | Description | Example |
|---:|---|---|---|---|
| 1 | `ORDER DATE` | Date (`DD-MM-YYYY`) | Date on which the order was placed. | `25-08-2026` |
| 2 | `INVOICE NUMBER` | Identifier (string) | Sequential invoice reference for the order line. | `INV-2026-000001` |
| 3 | `ORDER NUMBER` | Identifier (string) | Order reference. One order may contain several invoice lines / products. | `ORD-2026-000001` |
| 4 | `DOIPE CRM CODE` | Identifier (string) | Legacy Doipe/Oowia CRM customer-account code. Syntheticized where applicable. | `DOP0308CUST201604S024` |
| 5 | `DESIGN NUMBER` | Identifier (string) | Reference to the artwork/design applied to the product. | `DSN-1004` |
| 6 | `PROCESS TYPE` | Categorical (string) | Printing/finishing process used for the item. | `DTG LIGHT`, `DTG DARK`, `All Over Print COTTON`, `Glow In The Dark BLUE` |
| 7 | `WIDTH` | Integer | Print/product width, in inches. | `6`, `10`, `16` |
| 8 | `HEIGHT` | Integer | Print/product height, in inches. | `8`, `12`, `16` |
| 9 | `Qty` | Integer | Quantity of the item on the invoice line. | `1` |
| 10 | `GENDER` | Categorical (string) | Product category / audience segment. | `Kids`, `Male`, `Female`, `Home & Decor` |
| 11 | `DOIPE PRODUCT SKU` | Identifier (string) | SKU encoding category, gender, colour, size and design. | `DOIPE-KID-Kid-NAV-4-1004` |
| 12 | `COLOUR` | Categorical (string) | Base product colour. | `NAVY`, `MAROON`, `OLIVE`, `WHITE`, `BLACK` |
| 13 | `SIZE` | Categorical (string) | Product size; format varies by product type (apparel letters/numbers, home & decor dimensions, mug ounces, one-size). | `S`, `M`, `L`, `4`, `16x16`, `11 OZ`, `ONE SIZE` |
| 14 | `MOCKUP URL` | URL (string) | Link to the product mockup image on Oowia's mockup host. | `https://mockups.oowia.in/DOIPE-KID-Kid-NAV-4-1004.png` |
| 15 | `DESCRIPTION` | Free text | Human-readable description of the item, print process, colour and size. | `Male Polo with DTG LIGHT finish in Olive (L)` |
| 16 | `REMARK` | Free text (optional) | Additional order note, when present. | `Customer provided artwork` |
| 17 | `CUSTOMER NAME` | Synthetic PII (string) | **Synthetic** customer name; not a real person. | `Neha Gandhi` |
| 18 | `CUSTOMER MOBILE` | Synthetic PII (10-digit string) | **Synthetic** 10-digit mobile number; not a real contact number. | `6761000000` |
| 19 | `CUSTOMER ADDRESS` | Synthetic PII (string) | **Synthetic** postal address, including street, city, PIN and state. | `300, Market Road Road, VADODARA - 390001, GUJARAT` |
| 20 | `ORDER TYPE` | Categorical (string) | Payment mode for the order. | `COD`, `Prepaid` |
| 21 | `ORDER VALUE` | Decimal | Order line value in INR. | `905.45` |
| 22 | `PIN` | 6-digit code (string) | Indian Postal Index Number for the delivery location. | `390001` |
| 23 | `CITY` | Categorical (string) | Delivery city. | `VADODARA`, `CHANDIGARH`, `PATNA` |
| 24 | `STATE` | Categorical (string) | Delivery state. | `GUJARAT`, `HARYANA`, `BIHAR` |
| 25 | `NECK LABEL` | Yes/No | Whether a neck label was included on the garment. | `Yes`, `No` |
| 26 | `NECK LABEL DESIGN` | Categorical (string, optional) | Design applied to the neck label. | `OOWIA-DSN-1004`, `CUSTOM TEXT`, `BRAND LOGO` |
| 27 | `HANG TAG` | Yes/No | Whether a hang tag was included. | `Yes`, `No` |
| 28 | `HANG TAG DESIGN` | Categorical (string, optional) | Design applied to the hang tag. | `QR TAG`, `PRICE TAG`, `BRAND TAG` |
| 29 | `PACKAGING` | Categorical (string, optional) | Packaging type used for dispatch. | `Regular`, `Box Packaging`, `Tube Packaging`, `Compressed Packaging` |
| 30 | `PACKAGING DESIGN` | Categorical (string, optional) | Print/label applied to the packaging. | `BRAND PRINT`, `FRAGILE` |
| 31 | `COURIER PARTNER` | Categorical (string) | Courier/service used for the shipment. | `BlueDart Air`, `BlueDart Surface`, `Delhivery Surface` |
| 32 | `AWB #` | Identifier (string, optional) | Courier airway bill / tracking number. Blank when not yet assigned. | `BD3733616459` |
| 33 | `PRODUCTION COST (Inc. GST)` | Decimal | Production cost including GST, in INR. | `562.49` |
| 34 | `DELIVERY STATUS` | Categorical (string) | Current delivery/shipment state. | `Delivered`, `In Transition`, `In Production`, `RTO Delivered`, `Reached Location` |
| 35 | `Last Track Info` | Free text (optional) | Most recent tracking event description. | `Reached VADODARA delivery centre` |
| 36 | `Last Location` | Categorical (string, optional) | Location of the most recent tracking event. | `VADODARA`, `KOLKATA`, `NEW DELHI` |

## Notes for users

- **Granularity:** one row = one invoice line. A single `ORDER NUMBER` can appear on multiple rows when an order contains multiple products.
- **Missing values:** optional fields (`REMARK`, `AWB #`, `NECK LABEL DESIGN`, `HANG TAG DESIGN`, `PACKAGING`, `PACKAGING DESIGN`, `Last Track Info`, `Last Location`) may be empty — for example, an order still `In Production` has no AWB or tracking info yet.
- **Date format:** dates use `DD-MM-YYYY`, not ISO `YYYY-MM-DD`; parse with an explicit format when loading.
- **`SIZE` is heterogeneous:** it mixes apparel sizes, numeric child sizes, home-textile dimensions (`16x16`), mug capacity (`11 OZ`) and `ONE SIZE`. Treat it as a categorical string, not a single numeric scale.
- **`MOCKUP URL`:** these links point to Oowia's mockup host and may change or become unavailable over time; do not rely on them as a permanent asset.
- **PII:** names, mobile numbers and addresses are synthetic. Do not attempt to re-identify individuals from this dataset.
