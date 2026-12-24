# Priceline Reviews Scraper: Python & JavaScript examples

Download the guest reviews of any hotel on Priceline as JSON, CSV or Excel, with liked and disliked remarks in separate fields.

These examples use the [Priceline Reviews Scraper](https://apify.com/knagymate/priceline-reviews-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by Priceline.

## What you get

- Guest score from 1 to 10, review text, and what the guest liked and disliked in two separate fields
- Traveler type as a label and as a code (`COUPLE`, `SOLO`, `BUSINESS`, `FAMILY_WITH_TEENS`...), review month and reviewer location (mostly a country code, sometimes a US city and state)
- Hotel averages on every row: overall, cleanliness, staff and location score, and the number of reviews
- Filters for score, traveler type and season, which can be combined
- Sort by newest, highest or lowest score, and stop at a cutoff month for scheduled runs

All fields are described in [FIELDS.md](FIELDS.md). [sample/sample.csv](sample/sample.csv) has 60 real rows. Names, locations and review IDs are left out, and long texts are shortened.

## Who it is for

- **Hotel managers:** find the problems that come up again and again in low-score reviews
- **Reputation agencies:** collect the new reviews of every client hotel once a month
- **Travel and market researchers:** compare what couples, families and business travelers say about the same hotel
- **NLP and sentiment research:** use the liked and disliked remarks as text that is already labelled as praise or criticism

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

Needs Python 3.10 or newer: `apify-client` 3 doesn't install on older versions, such as the Python 3.9 that comes with macOS.

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "hotelUrl": "https://www.priceline.com/hotel-deals/en-us/P3000015284/H46744/flamingo-las-vegas.ssp",
    "maxReviews": 25
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/priceline-reviews-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("entryDate"), item.get("score"), item.get("reviewerTypeCode"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  hotelUrl: "https://www.priceline.com/hotel-deals/en-us/P3000015284/H46744/flamingo-las-vegas.ssp",
  maxReviews: 25
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/priceline-reviews-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.entryDate, item.score, item.reviewerTypeCode);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

## What it costs

You pay per result plus a small start fee. ~1,000 reviews ≈ $3.02 on the Free plan.

| Results | Free plan | Gold plan and above, about |
|---|---|---|
| 50 reviews | $0.17 | $0.10 |
| 1,000 reviews | $3.02 | $2.00 |
| 10,000 reviews | $30.02 | $20.00 |

Prices as of December 2026; the [Store page](https://apify.com/knagymate/priceline-reviews-scraper) always shows the current ones. The examples stop at 50 reviews, and the quick start scripts also set a $0.50 limit per run.

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. The dates are examples, so set your own.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Read the newest reviews of a hotel | The 50 newest reviews of one hotel, from all travelers and with all scores. | [latest-reviews.json](examples/latest-reviews.json) | [Run it](https://apify.com/knagymate/priceline-reviews-scraper) |
| Find complaints | The newest reviews with a score of 4 or lower. Read `negativeRemark` for the problems. | [find-complaints.json](examples/find-complaints.json) | [Run it](https://apify.com/knagymate/priceline-reviews-scraper) |
| Monitor new reviews | Only reviews from the cutoff month or newer. Move the date forward on every scheduled run. | [monitor-new-reviews.json](examples/monitor-new-reviews.json) | [Run it](https://apify.com/knagymate/priceline-reviews-scraper) |
| Family reviews from the summer | Only reviews by families with teens or young children, written from June to August of any year. | [family-summer-reviews.json](examples/family-summer-reviews.json) | [Run it](https://apify.com/knagymate/priceline-reviews-scraper) |
| See what business travelers think | The newest reviews by business travelers only. Change the code to `SOLO`, `COUPLE` or `GROUP` to compare guests. | [business-travelers.json](examples/business-travelers.json) | [Run it](https://apify.com/knagymate/priceline-reviews-scraper) |
| Collect the best reviews | The highest scores first. Read `positiveRemark` to see what guests praise. | [best-reviews.json](examples/best-reviews.json) | [Run it](https://apify.com/knagymate/priceline-reviews-scraper) |

## FAQ

**Which links work?** Hotel pages such as `https://www.priceline.com/hotel-deals/en-us/P3000016152/H11286903/yotel-new-york-times-square.ssp` and booking pages such as `https://www.priceline.com/relax/at/11286903`. City searches, flights and rental cars don't work.

**Can I scrape several hotels?** One run covers one hotel. Start one run per hotel and merge the datasets by `hotelId`.

**What are the limits?** `maxReviews` is the number of reviews per run; it is 100 by default. Priceline lists only part of the reviews it counts, so `hotelReviewCount` can be higher than the number of reviews you can get.

**Why is there no exact review date?** Priceline shows only the month and year, for example `Nov 2026`. `cutoffDate` therefore ignores the day.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of Priceline and with the privacy laws that apply to you, especially if you store fields marked as personal in FIELDS.md.

## Related Actors by the same author

- [Kayak Reviews Scraper](https://apify.com/knagymate/apify-kayak-reviews-scraper): hotel reviews shown on Kayak.
- [Hotwire Reviews Scraper](https://apify.com/knagymate/hotwire-reviews-scraper): hotel reviews from Hotwire.
- [Agoda Reviews Scraper](https://apify.com/knagymate/fast-agoda-reviews-scraper): guest reviews of Agoda hotels and apartments.
- [Trip.com & Ctrip Reviews Scraper](https://apify.com/knagymate/trip-com-reviews-scraper): hotel reviews from Trip.com and Ctrip.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
