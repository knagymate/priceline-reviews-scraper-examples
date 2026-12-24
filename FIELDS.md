# Output fields of the Priceline Reviews Scraper

Generated from the dataset schema of the Actor. `a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened.
Fields marked **personal** can identify a person, so they have no example here. Leave them out of your export if you don't need them.

| Field | Type | Description | Example |
|---|---|---|---|
| `reviewId` | string | Priceline review ID | **personal** |
| `genericText` | string | Main review text | `Absolutely horrible. I will never stay at this hotel again.…` |
| `positiveRemark` | string | What the guest liked | `So hard to check in and parking of hotel is hard for first…` |
| `negativeRemark` | string | What the guest did not like | `The AC controller on the wall was out of control and was…` |
| `score` | number | Overall score (1-10) | `10` |
| `reviewerLocation` | string | Reviewer's country code, e.g. us | **personal** |
| `reviewerType` | string | Traveler type label, e.g. Traveling as a Couple | `Family with Young Children` |
| `entryDate` | string | Review month and year, e.g. Apr 2025 | `Dec 2026` |
| `reviewerName` | string | Reviewer's first name as shown on Priceline | **personal** |
| `reviewerTypeCode` | string | Machine-readable traveler type, e.g. COUPLE, SOLO | `FAMILY_WITH_YOUNG_CHILDREN` |
| `hotelId` | string | Priceline hotel ID | `49205` |
| `hotelUrl` | string | Hotel URL given in the input | `https://www.priceline.com/hotel-deals/en-us/P3000015284/H492…` |
| `hotelOverallScore` | number | Hotel's average overall score on Priceline (1-10) | `7.3` |
| `hotelCleanlinessScore` | number | Hotel's average cleanliness score (1-10) | `7.7` |
| `hotelStaffScore` | number | Hotel's average staff score (1-10) | `7.7` |
| `hotelLocationScore` | number | Hotel's average location score (1-10) | `8` |
| `hotelReviewCount` | integer | Total number of reviews Priceline shows for the hotel | `16761` |
