import unittest

from article_generation_helpers import article_quality_issues, infer_topic_metadata


class ArticleGenerationHelperTests(unittest.TestCase):
    def test_manual_topic_selects_image_category(self):
        image_key, category = infer_topic_metadata(
            "Como o Pix mudou os pagamentos no condomínio"
        )

        self.assertEqual(image_key, "tecnologia")
        self.assertEqual(category, "Tecnologia")

    def test_article_validation_rejects_short_or_understructured_output(self):
        short_article = "\n\n".join(
            f"## Seção {index}\nConteúdo da seção."
            for index in range(1, 5)
        )

        issues = article_quality_issues(short_article)

        self.assertTrue(any("at least 1200 required" in issue for issue in issues))
        self.assertFalse(any("sections" in issue for issue in issues))

    def test_article_validation_accepts_minimum_length_and_sections(self):
        sections = [f"## Seção {index}" for index in range(1, 5)]
        content = "\n\n".join(sections + ["palavra " * 1196])

        self.assertEqual(article_quality_issues(content), [])


if __name__ == "__main__":
    unittest.main()
