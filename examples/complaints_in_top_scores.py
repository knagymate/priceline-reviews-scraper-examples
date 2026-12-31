"""What do guests complain about when they give a hotel 10 out of 10?

pip install -r requirements.txt
export APIFY_TOKEN=<your token from https://console.apify.com/settings/integrations>
python complaints_in_top_scores.py <Priceline hotel page>
"""

import os
import re
import sys
from collections import Counter
from decimal import Decimal

# An answer that only uses these words is no complaint, for example "Nothing, everything was great".
NO_COMPLAINT = set("""
a about absolutely all amazing an and any anything as at awesome beautiful can cant clean complain complaint complaints
could did didnt disliked dislike do dont enjoyed everything excellent experience fantastic fine for from good great had
happy have honestly hotel i in is issue issues it its just like liked lol love loved lovely me my na nada negative nice
no none not nothing of ok okay our overall perfect place problem problems property really say single stay that the there
thing things think this to us very was we well were what with wonderful would wrong n one every
""".split())
TOPICS = {
    "dirt": r"\bdirt|filth|\bstain|\bdust|not clean|n.?t clean|\bmou?ld|cockroach|\bbugs?\b",
    "staff": r"\bstaff|\brude|unfriendly|receptionist|front desk",
    "price, fees": r"\bfees?\b|deposit|expensive|overpriced|\bprices?\b|\bcharged?\b|\$",
    "parking": r"\bparking\b|valet",
    "elevator": r"elevator|\blifts?\b",
    "noise": r"\bnois|\bloud|thin walls",
    "breakfast, food": r"breakfast|\bfood\b|coffee",
    "bed": r"\bbeds?\b|mattress|pillow",
}


def complaints(reviews):
    """The disliked remarks without empty answers and answers such as 'Nothing, all good'."""
    texts = [(review.get("negativeRemark") or "").strip() for review in reviews]
    words = [re.findall(r"[a-z0-9]+", re.sub(r"['\u2019]", "", text.lower())) for text in texts]
    return [text for text, used in zip(texts, words) if not NO_COMPLAINT.issuperset(used)]


def count_topics(texts):
    return Counter(topic for text in texts for topic, words in TOPICS.items() if re.search(words, text, re.I))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    from apify_client import ApifyClient

    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run_input = {"hotelUrl": sys.argv[1], "maxReviews": 50, "minScore": 10}
    # max_total_charge_usd stops the run before it can cost more than this.
    run = client.actor("knagymate/priceline-reviews-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))
    reviews = list(client.dataset(run.default_dataset_id).iterate_items())
    found = complaints(reviews)
    print(f"{len(found)} of {len(reviews)} guests with a perfect score also named a flaw")
    for topic, count in count_topics(found).most_common():
        print(f"  {topic}: {count}")
