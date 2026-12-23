import unittest
from log_summary import summarize

class SummaryTests(unittest.TestCase):
    def test_counts(self):
        result = summarize(['{"level":"INFO","service":"api"}',
                            '{"level":"error","service":"api"}',
                            '{"level":"info","service":"jobs"}'])
        self.assertEqual(result["valid"], 3)
        self.assertEqual(result["by_level"], {"error": 1, "info": 2})
        self.assertEqual(result["by_service"], {"api": 2, "jobs": 1})

    def test_invalid_and_blank(self):
        r = summarize([" ", "garbled", "[]", '{"level":4,"service":"api"}'])
        self.assertEqual((r["malformed"], r["blank"]), (3, 1))

    def test_unknown_labels(self):
        r = summarize(['{"level":"fatal","service":"api"}',
                       '{"level":"info","service":"with a space"}'])
        self.assertEqual(r["malformed"], 2)

    def test_no_message_exposure(self):
        r = summarize(['{"level":"warning","service":"api","message":"private text"}'])
        self.assertNotIn("private text", str(r))

    def test_empty(self):
        self.assertEqual(summarize([])["valid"], 0)

if __name__ == "__main__":
    unittest.main()
