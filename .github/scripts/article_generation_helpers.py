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
    return issues
