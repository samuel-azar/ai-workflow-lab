import unittest
from router import route

CASES = [
    ("pickup", "move my collection window please"),
    ("pickup", "I missed pickup"),
    ("pickup", "store closed early"),
    ("stock", "bags are sold out"),
    ("stock", "our stock count is incorrect"),
    ("stock", "inventory quantity seems off"),
    ("billing", "was charged twice today"),
    ("billing", "duplicate charge on my bank card"),
    ("billing", "my refund is missing"),
    ("review", "reset my password"),
    ("review", "hello"),
    ("review", ""),
    ("review", "stock count mismatch duplicate card charge"),
]


class TestRouter(unittest.TestCase):
    def test_routes(self):
        for expected, query in CASES:
            with self.subTest(query=query):
                self.assertEqual(route(query)["queue"], expected)

    def test_strict_policy(self):
        self.assertEqual(route("duplicate card charge", margin=2)["queue"], "review")


if __name__ == "__main__":
    for label, query in CASES:
        result = route(query)
        print(label, result['queue'], result['similarity'], result['gap'], query)
    unittest.main()
