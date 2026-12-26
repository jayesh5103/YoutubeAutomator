import sys
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "studio"))

from api.index import app  # noqa: E402


class TestWebStudio(unittest.TestCase):
    def test_studio_ui_and_generate_demo(self) -> None:
        client = TestClient(app)
        home = client.get("/")
        self.assertEqual(home.status_code, 200)
        self.assertIn("YoutubeAutomator Web Studio", home.text)

        health = client.get("/api/health")
        self.assertEqual(health.status_code, 200)
        self.assertEqual(health.json()["status"], "ok")

        gen = client.post(
            "/api/generate",
            json={"topic": "Binary Search interview trick", "mode": "demo"},
        )
        self.assertEqual(gen.status_code, 200)
        body = gen.json()
        self.assertEqual(body["category"], "searching")
        self.assertGreaterEqual(len(body["beats"]), 4)


if __name__ == "__main__":
    unittest.main()
