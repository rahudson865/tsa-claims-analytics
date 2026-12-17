# Methodology and data dictionary

Exact duplicate rows are removed before analysis. Raw columns remain available; derived numeric amounts strip dollar signs, commas, and semicolons. Invalid numeric values remain missing. Received dates are parsed as day-abbreviated month-two-digit year; only 2002–2015 is used for the historical trend (278 records excluded). This is an analytical window, not a claim that every excluded date is erroneous.

| Input field | Meaning / use |
|---|---|
| Claim Number | Source claim identifier; not assumed unique |
| Date Received | Received date; derived received year |
| Incident Date | Source incident date; retained |
| Airport Code, Airport Name | Airport identifier and label |
| Airline Name | Reported airline; retained |
| Claim Type, Claim Site | Operational categories; dash placeholders treated as missing |
| Item | Reported item; retained |
| Claim Amount | Requested monetary amount; parsed USD |
| Close Amount | Recorded closure amount; parsed USD |
| Status | Source processing status; retained |
| Disposition | Approve in Full, Settle, Deny, or missing |
| IATACode, Country | Airport lookup key and country filter |
| LatitudeDecimalDegrees, LongitudeDecimalDegrees | Coordinates used for mapping |
| Other airport fields | ICAO code, airport name, city, altitude, and coordinate components; retained in lookup input |
| State shapefile geometry | Geographic background, transformed to EPSG:4326 |

Approval/settlement rates use both all records and known dispositions. Settlement ratios use approved/settled records with positive requested amounts and nonnegative close amounts; mean 78.28%, median 100%, 588 ratios exceed 100%. The chart displays only 0–100%, while summary statistics retain all eligible ratios. No causal or fraud conclusions are drawn. The financial histogram truncates display at the 99th percentile; the annual trend sums available nonnegative close amounts without outlier trimming. Airport joins exclude conflicting coordinate pairs and invalid or zero coordinates; the map shows the contiguous US viewport only. Airport volumes are not normalized by passenger traffic.
