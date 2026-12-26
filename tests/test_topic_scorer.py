import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import yt_automator  # noqa: E402,F401

from topic_scorer import categorize_topic, extract_keywords, score_topic


class TestTopicScorer(unittest.TestCase):
    def test_categorize_topic(self) -> None:
        self.assertEqual(categorize_topic("Binary Search in 60 seconds"), "searching")
        self.assertEqual(categorize_topic("Dynamic Programming Knapsack"), "dp")
        self.assertEqual(categorize_topic("BFS and DFS Graph Traversal"), "graphs")
        self.assertEqual(categorize_topic("Career tips for developers"), "other")

    def test_extract_keywords_known_and_fallback(self) -> None:
        self.assertIn("binary search", extract_keywords("Master Binary Search today"))
        fallback = extract_keywords("Explain recursion vs iteration")
        self.assertIn("recursion", fallback)

    def test_score_topic_defaults_to_neutral(self) -> None:
        self.assertEqual(score_topic("Binary Search", {}), 50.0)
        self.assertAlmostEqual(score_topic("Binary Search", {"binary search": 82.0}), 82.0)


if __name__ == "__main__":
    unittest.main()
