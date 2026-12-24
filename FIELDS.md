# Input and output fields of the Priceline Reviews Scraper

The names are the same as in the Actor on Apify.

## Input

| Field | Type | Default | Description |
|---|---|---|---|
| `hotelUrl` | string | required | Priceline hotel page URL to scrape reviews from, e.g. `https://www.priceline.com/hotel-deals/en-us/P3000016152/H11286903/yotel-new-york-times-square.ssp`. Booking page URLs like `https://www.priceline.com/relax/at/11286903/...` work too. |
| `maxReviews` | integer | `100` | Maximum number of reviews to scrape. |
| `cutoffDate` | string | – | Only return reviews from this month or newer. Priceline only shows the month and year of a review, so the day is ignored (2025-03-15 means March 2025 and newer). |
| `sortBy` | string | `MOST_RECENT` | Order in which Priceline returns the reviews. With the default order the run stops at the cutoff date; with the other orders older reviews are skipped instead. One of `MOST_RECENT`, `HIGHEST_SCORE`, `LOWEST_SCORE`. |
| `travelerTypes` | array | – | Only return reviews from these traveler types. Leave empty for all, including reviews without a traveler type. Several values return reviews matching any of them. Any of `BUSINESS`, `COUPLE`, `FAMILY_WITH_TEENS`, `FAMILY_WITH_YOUNG_CHILDREN`, `GROUP`, `SENIOR`, `SOLO`. |
| `minScore` | integer | – | Only return reviews with an overall score of at least this value. From 1 to 10. |
| `maxScore` | integer | – | Only return reviews with an overall score of at most this value. From 1 to 10. |
| `timeOfYear` | array | – | Only return reviews written in these seasons. Leave empty for all. Several values return reviews matching any of them. Any of `DEC_FEB`, `MAR_MAY`, `JUN_AUG`, `SEP_NOV`. |

## Output

`a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened.
Fields marked **personal** can identify a person, so they have no example here. Leave them out of your export if you don't need them.
A value the site does not show is `null` or empty.

| Field | Type | Description | Example |
|---|---|---|---|
| `reviewId` | string | Priceline review ID | **personal** |
| `genericText` | string | Main review text | `Absolutely horrible. I will never stay at this hotel again.…` |
| `positiveRemark` | string | What the guest liked | `So hard to check in and parking of hotel is hard for first…` |
| `negativeRemark` | string | What the guest did not like | `The AC controller on the wall was out of control and was…` |
| `score` | number | Overall score (1-10) | `10` |
| `reviewerLocation` | string | Reviewer's location as shown on Priceline: usually a lower-case country code, e.g. us. Some reviews have a US city and state, e.g. Cheyenne, WY, or an upper-case code instead. Can be empty | **personal** |
| `reviewerType` | string | Traveler type label, e.g. Traveling as a Couple. Empty when reviewerTypeCode is UNKNOWN | `Family with Young Children` |
| `entryDate` | string | Review month and year, e.g. Apr 2025 | `Dec 2026` |
| `reviewerName` | string | Reviewer's first name as shown on Priceline | **personal** |
| `reviewerTypeCode` | string | Machine-readable traveler type, e.g. COUPLE, SOLO. UNKNOWN when Priceline gives no type | `FAMILY_WITH_YOUNG_CHILDREN` |
| `hotelId` | string | Priceline hotel ID | `49205` |
| `hotelUrl` | string | Hotel URL given in the input | `https://www.priceline.com/hotel-deals/en-us/P3000015284/H492…` |
| `hotelOverallScore` | number | Hotel's average overall score on Priceline (1-10) | `7.3` |
| `hotelCleanlinessScore` | number | Hotel's average cleanliness score (1-10) | `7.7` |
| `hotelStaffScore` | number | Hotel's average staff score (1-10) | `7.7` |
| `hotelLocationScore` | number | Hotel's average location score (1-10) | `8` |
| `hotelReviewCount` | integer | Total number of reviews Priceline shows for the hotel | `16761` |
