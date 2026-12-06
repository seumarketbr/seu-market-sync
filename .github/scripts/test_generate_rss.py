import json
import tempfile
import unittest
from pathlib import Path

from generate_rss import parse_post


class GenerateRssTests(unittest.TestCase):
    def test_uses_cover_image_field_from_blog_posts(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "article.json"
            path.write_text(
                json.dumps(
                    {
                        "title": "Artigo de teste",
                        "slug": "artigo-de-teste",
                        "excerpt": "Resumo de teste",
                        "coverImage": "https://images.example/cover.jpg",
                        "date": "2026-12-06",
                    }
                ),
                encoding="utf-8",
            )

            parsed = parse_post(path, {})

        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["image_url"], "https://images.example/cover.jpg")


if __name__ == "__main__":
    unittest.main()
