import re


TOPIC_HINTS = (
    ("sustentabilidade", ("sustentabilidade", "sustentável", "deslocamento")),
    ("implantacao", ("implantação", "implantacao", "instalação", "instalacao")),
    ("sindico", ("síndico", "sindico", "assembleia")),
    ("seguranca", ("segurança", "seguranca", "câmera", "camera")),
    ("valorizacao", ("valorização", "valorizacao", "amenities")),
    ("espaco", ("espaço", "espaco", "metragem", "modelos")),
    ("conveniencia", ("conveniência", "conveniencia", "mix de produtos")),
    ("gestao", ("gestão", "gestao", "estoque")),
    ("tecnologia", ("tecnologia", "pix", "pagamento", "dados")),
)

CATEGORIES = {
    "sustentabilidade": "Sustentabilidade",
    "implantacao": "Guias",
    "sindico": "Para síndicos",
    "seguranca": "Tecnologia",
    "valorizacao": "Gestão condominial",
    "espaco": "Modelos",
    "conveniencia": "Como funciona",
    "gestao": "Gestão condominial",
    "tecnologia": "Tecnologia",
    "mercado_autonomo": "Como funciona",
}


def infer_topic_metadata(topic: str) -> tuple[str, str]:
    normalized = topic.casefold()
    image_key = "mercado_autonomo"
    for candidate, hints in TOPIC_HINTS:
        if any(hint in normalized for hint in hints):
            image_key = candidate
            break
    return image_key, CATEGORIES[image_key]


def fallback_article_title(topic: str, max_length: int = 100) -> str:
    title = " ".join(topic.split())
    if len(title) <= max_length:
        return title
    prefix = title[: max_length - 3].rsplit(" ", 1)[0].rstrip(" ,;:")
    return f"{prefix or title[: max_length - 3]}..."


def fallback_excerpt(content: str, max_length: int = 200) -> str:
    paragraphs = [
        re.sub(r"\s+", " ", paragraph).strip()
        for paragraph in re.split(r"\n\s*\n", content)
        if paragraph.strip() and not paragraph.lstrip().startswith("#")
    ]
    if not paragraphs:
        return ""

    excerpt = re.split(r"(?<=[.!?])\s+", paragraphs[0], maxsplit=1)[0].strip()
    if len(excerpt) <= max_length:
        return excerpt
    prefix = excerpt[: max_length - 3].rsplit(" ", 1)[0].rstrip(" ,;:")
    return f"{prefix or excerpt[: max_length - 3]}..."


def normalize_article_punctuation(content: str) -> str:
    return re.sub(r"\s*[—–]\s*", ", ", content)


def article_quality_issues(
    content: str, min_words: int = 1200, min_sections: int = 4
) -> list[str]:
    issues = []
    word_count = len(content.split())
    section_count = len(re.findall(r"(?m)^##\s+\S", content))
    if word_count < min_words:
        issues.append(f"{word_count} words; at least {min_words} required")
    if section_count < min_sections:
        issues.append(f"{section_count} sections; at least {min_sections} required")
    if re.search(r"\bseu market br\b", content, flags=re.IGNORECASE):
        issues.append("company name must not appear in article content")
    if re.search(r"(?m)^\s*(?:[-*]|\d+[.)])\s+", content):
        issues.append("lists are not allowed")
    if re.search(r"(?m)^#{3,}\s", content):
        issues.append("only level-two section headings are allowed")
    if re.search(r"https?://", content, flags=re.IGNORECASE):
        issues.append("URLs are not allowed")
    if re.search(r"(?<!\*)\*(?!\*)[^*\n]+\*(?!\*)", content):
        issues.append("single-asterisk italics are not allowed")
    if "—" in content or "–" in content:
        issues.append("em dashes and en dashes are not allowed")
    return issues
