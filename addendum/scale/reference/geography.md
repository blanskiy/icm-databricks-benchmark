# Geography reference

Nations, their region and the sales office that covers them. Region groups follow rules.md. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

| Nation | Region | Region group (rules.md) | Sales office | Currency handling | Tax regime |
| --- | --- | --- | --- | --- | --- |
| ALGERIA | AFRICA | EMEA | Algiers | DZD invoices converted at month-end rate | VAT 19% |
| ETHIOPIA | AFRICA | EMEA | Addis Ababa | ETB, converted monthly | VAT 15% |
| KENYA | AFRICA | EMEA | Nairobi | KES, converted monthly | VAT 16% |
| MOROCCO | AFRICA | EMEA | Casablanca | MAD, converted monthly | VAT 20% |
| MOZAMBIQUE | AFRICA | EMEA | Maputo | MZN, converted monthly | VAT 16% |
| ARGENTINA | AMERICA | Americas | Buenos Aires | ARS, converted weekly because of inflation | VAT 21% |
| BRAZIL | AMERICA | Americas | Sao Paulo | BRL, converted monthly | ICMS varies by state |
| CANADA | AMERICA | Americas | Toronto | CAD, converted monthly | GST/HST by province |
| PERU | AMERICA | Americas | Lima | PEN, converted monthly | IGV 18% |
| UNITED STATES | AMERICA | Americas | Chicago | reporting currency | sales tax by state |
| CHINA | ASIA | APAC | Shanghai | CNY, converted monthly | VAT 13% |
| INDIA | ASIA | APAC | Mumbai | INR, converted monthly | GST 18% |
| INDONESIA | ASIA | APAC | Jakarta | IDR, converted monthly | VAT 11% |
| JAPAN | ASIA | APAC | Tokyo | JPY, converted monthly | consumption tax 10% |
| VIETNAM | ASIA | APAC | Ho Chi Minh City | VND, converted monthly | VAT 10% |
| FRANCE | EUROPE | EMEA | Paris | EUR, converted monthly | VAT 20% |
| GERMANY | EUROPE | EMEA | Frankfurt | EUR, converted monthly | VAT 19% |
| ROMANIA | EUROPE | EMEA | Bucharest | RON, converted monthly | VAT 19% |
| RUSSIA | EUROPE | EMEA | Moscow | RUB, converted monthly | VAT 20% |
| UNITED KINGDOM | EUROPE | EMEA | London | GBP, converted monthly | VAT 20% |
| EGYPT | MIDDLE EAST | EMEA | Cairo | EGP, converted monthly | VAT 14% |
| IRAN | MIDDLE EAST | EMEA | Tehran | IRR, converted monthly | VAT 9% |
| IRAQ | MIDDLE EAST | EMEA | Baghdad | IQD, converted monthly | sales tax varies |
| JORDAN | MIDDLE EAST | EMEA | Amman | JOD, converted monthly | GST 16% |
| SAUDI ARABIA | MIDDLE EAST | EMEA | Riyadh | SAR, converted monthly | VAT 15% |

## Notes

- Nation and region names are upper case in the data.
- Currency handling and tax regime describe the source systems; all stored amounts are already in the reporting currency and no metric includes tax.
- Sales offices are an organizational grouping only; they are not stored in the tables and are not a reporting dimension in metrics.md.

