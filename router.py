"""Route a support request to a reviewed playbook, or abstain."""
import argparse
import json
from collections import defaultdict

from sklearn.feature_extraction.text import TfidfVectorizer

PLAYBOOKS = {
    "pickup": ("Confirm collection window with store", [
        "customer missed pickup time", "store closed before collection",
        "change collection window", "can't pick up my bag today"]),
    "stock": ("Pause listing and check physical stock", [
        "sold out but still listed", "inventory quantity wrong",
        "no bags left in stock", "stock count mismatch"]),
    "billing": ("Request a payment review", [
        "charged twice for my order", "duplicate card charge",
        "refund missing", "payment failed but card charged"]),
}
EXAMPLES = [(label, text) for label, (_, rows) in PLAYBOOKS.items() for text in rows]
VECTOR = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
INDEX = VECTOR.fit_transform(text for _, text in EXAMPLES)


def route(query, threshold=0.30, margin=0.09):
    similarities = (INDEX @ VECTOR.transform([query]).T).toarray().ravel()
    scores = defaultdict(float)
    for (label, _), score in zip(EXAMPLES, similarities):
        scores[label] = max(scores[label], float(score))
    (best, top), (_, second) = sorted(scores.items(), key=lambda x: -x[1])[:2]
    accept = top >= threshold and top - second >= margin
    return dict(queue=best if accept else "review",
                suggestion=PLAYBOOKS[best][0] if accept else "Ask a human to triage",
                similarity=round(top, 3), gap=round(top - second, 3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("ticket")
    print(json.dumps(route(parser.parse_args().ticket), indent=2))
