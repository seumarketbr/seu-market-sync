import unittest

from article_generation_helpers import (
    article_quality_issues,
    fallback_article_title,
    fallback_excerpt,
    infer_topic_metadata,
    normalize_article_punctuation,
    title_to_slug,
)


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

    def test_article_validation_rejects_brand_mentions_and_urls(self):
        content = (
            "## Seção 1\n"
            + "palavra " * 1200
            + "\n\nSeu Market BR oferece isso. https://example.com"
        )

        issues = article_quality_issues(content)

        self.assertTrue(any("company name" in issue for issue in issues))
        self.assertTrue(any("URLs" in issue for issue in issues))

    def test_article_validation_rejects_lists_and_disallowed_punctuation(self):
        content = (
            "## Seção 1\n"
            + "palavra " * 1200
            + "\n\n- item de lista\n"
            + "### Subtítulo\n"
            + "*itálico*\n"
            + "uma frase — com travessão"
        )

        issues = article_quality_issues(content)

        self.assertTrue(any("lists" in issue for issue in issues))
        self.assertTrue(any("level-two" in issue for issue in issues))
        self.assertTrue(any("italics" in issue for issue in issues))
        self.assertTrue(any("dashes" in issue for issue in issues))

    def test_fallback_metadata_uses_topic_and_complete_sentence(self):
        topic = "Como o Pix mudou os pagamentos nos minimercados de condomínios"
        long_topic = (
            "Como o Pix e o pagamento por aproximacao estao mudando os "
            "minimercados em condominios"
        )
        content = (
            "## Panorama\n\n"
            "A forma de pagar mudou a rotina dos moradores. "
            "Essa é uma segunda frase para o resumo."
        )

        self.assertEqual(fallback_article_title(topic), topic)
        self.assertEqual(
            fallback_article_title(long_topic),
            "Como o Pix e o pagamento por aproximacao estao mudando os minimercados",
        )
        slug = title_to_slug(long_topic)
        self.assertLessEqual(len(slug), 80)
        self.assertTrue(slug.endswith("minimercados"))
        self.assertEqual(
            fallback_excerpt(content),
            "A forma de pagar mudou a rotina dos moradores.",
        )

    def test_normalizes_em_and_en_dashes_to_commas(self):
        self.assertEqual(
            normalize_article_punctuation("conceito — explicação – complemento"),
            "conceito, explicação, complemento",
        )


if __name__ == "__main__":
    unittest.main()
