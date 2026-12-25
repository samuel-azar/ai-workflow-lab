# A support router that can defer

A message such as “stock count mismatch duplicate card charge” contains two plausible issues. Assigning it to a single queue could hide a payment problem. This router compares the two best **distinct queues** before suggesting a playbook.

1. Fit character TF-IDF on 12 synthetic support examples.
2. Retrieve the closest example per queue using cosine similarity.
3. Require a top score of 0.30 and a lead of 0.09. Otherwise defer to a reviewer.

| Synthetic probe | Top similarity | Lead | Decision |
| --- | ---: | ---: | --- |
| I missed pickup | 0.679 | 0.536 | Pickup |
| reset my password | 0.202 | 0.060 | Review |
| stock count mismatch duplicate card charge | 0.711 | 0.007 | Review |

Run `python router.py "I missed pickup"` and `python test_router.py`. Nine single-intent probes routed as expected and four others deferred. These are hand-written regression checks. Similarity is not a probability, and this test set cannot establish real-world accuracy.

Before operational use, measure coverage and error among accepted tickets on independent, multilingual examples. Negation and unfamiliar phrasing can fool this baseline. The program suggests a queue only and never issues a refund.

## Reproduce

Use Python 3.12 in a fresh virtual environment.
Install dependencies with `python -m pip install -r requirements.txt`.
Run `python -m unittest -v` from the repository root. The demo and its tests run locally.
