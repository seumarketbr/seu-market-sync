import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlparse

from image_search import search_pexels_image
from update_cover_images import find_missing_covers


class FakeResponse:
    def __init__(self, body):
        self.body = json.dumps(body).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return self.body


class SearchPexelsImageTests(unittest.TestCase):
    def test_returns_landscape_url_and_source_metadata(self):
        response = FakeResponse({
            "photos": [{
                "src": {"landscape": "https://images.pexels.com/photo.jpg"},
                "photographer": "Jane Doe",
                "url": "https://www.pexels.com/photo/example/",
            }]
        })
        with patch("image_search.urllib.request.urlopen", return_value=response) as urlopen:
            result = search_pexels_image("mini market", "test-key")

        request = urlopen.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "test-key")
        self.assertIn("SeuMarketBRBlog", request.get_header("User-agent"))
        self.assertEqual(result["image_url"], "https://images.pexels.com/photo.jpg")
        self.assertEqual(result["photographer"], "Jane Doe")
        self.assertEqual(result["source_url"], "https://www.pexels.com/photo/example/")

    def test_uses_fallback_when_primary_query_has_no_results(self):
        responses = [
            FakeResponse({"photos": []}),
            FakeResponse({"photos": [{
                "src": {"large": "https://images.pexels.com/fallback.jpg"},
                "photographer": "Jane Doe",
                "url": "https://www.pexels.com/photo/fallback/",
            }]}),
        ]
        with patch("image_search.urllib.request.urlopen", side_effect=responses) as urlopen:
            result = search_pexels_image("specific topic", "test-key", "convenience store")

        fallback_url = urlopen.call_args_list[1].args[0].full_url
        self.assertEqual(parse_qs(urlparse(fallback_url).query)["query"], ["convenience store"])
        self.assertEqual(result["image_url"], "https://images.pexels.com/fallback.jpg")

    def test_requires_api_key(self):
        with self.assertRaisesRegex(RuntimeError, "PEXELS_API_KEY"):
            search_pexels_image("mini market", "")

    def test_rejects_invalid_api_key(self):
        error = HTTPError(
            "https://api.pexels.com/v1/search",
            401,
            "Unauthorized",
            None,
            io.BytesIO(b"Invalid API key"),
        )
        with patch("image_search.urllib.request.urlopen", side_effect=error):
            with self.assertRaisesRegex(RuntimeError, "HTTP 401"):
                search_pexels_image("mini market", "bad-key")

    def test_batch_updater_only_selects_articles_missing_a_cover(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            manifest_path = Path(temp_dir) / "manifest.json"
            missing_path = Path(temp_dir) / "missing.json"
            covered_path = Path(temp_dir) / "covered.json"
            manifest_path.write_text(json.dumps({"posts": ["missing"]}), encoding="utf-8")
            missing_path.write_text(
                json.dumps({"slug": "missing", "coverImage": ""}), encoding="utf-8"
            )
            covered_path.write_text(
                json.dumps({"slug": "covered", "coverImage": "https://example.com/image.jpg"}),
                encoding="utf-8",
            )

            result = find_missing_covers([
                str(manifest_path),
                str(missing_path),
                str(covered_path),
            ])

        self.assertEqual(result, [(str(missing_path), {"slug": "missing", "coverImage": ""})])


if __name__ == "__main__":
    unittest.main()
