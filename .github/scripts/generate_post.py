import os, json, urllib.request, urllib.error, sys, random, re, unicodedata
import time
from datetime import datetime, timezone
from image_search import search_pexels_image
from article_generation_helpers import article_quality_issues, infer_topic_metadata

now = datetime.now(timezone.utc)
today = now.strftime("%Y-%m-%d")
hour = now.hour
api_key = os.environ.get("OPENROUTER_API_KEY", "")
if not api_key:
    print("ERRO: OPENROUTER_API_KEY nao definida.")
    sys.exit(1)
pexels_key = os.environ.get("PEXELS_API_KEY", "")

SEU_MARKET_BR_FACTS = """
O Seu Market BR é uma empresa brasileira que atua com minimercados autônomos 24 horas em condomínios.
A operação utiliza modelo de self-checkout.
Os meios de pagamento autorizados são Pix, crédito, débito e aproximação.
A implantação para o condomínio é gratuita.
Existem os seguintes modelos de estrutura: Compact (2x2m), Wall (3x1m), Smart (3x2m), Prime (4x2m).
O Seu Market BR possui câmeras em nuvem.
O Seu Market BR possui recursos de alertas de estoque.
O suporte é realizado via WhatsApp.
Site oficial e único link permitido: https://seumarketbr.com.br
"""

PEXELS_QUERIES = {
    "mercado_autonomo": "self service mini market convenience store interior",
    "sindico": "condominium building manager professional",
    "tecnologia": "digital payment kiosk touchscreen technology",
    "seguranca": "security camera surveillance building modern",
    "espaco": "convenience store shelves interior organized",
    "conveniencia": "grocery store shelves food drinks products",
    "implantacao": "retail store installation shelving modern",
    "gestao": "property management building modern office",
    "valorizacao": "luxury residential building exterior architecture",
    "sustentabilidade": "sustainable modern building green architecture",
}
DEFAULT_PEXELS_QUERY = "modern convenience store interior clean"

TOPICOS_OPERACIONAL = [
    ("mercado_autonomo", "Como funciona um minimercado autônomo 24h instalado dentro de um condomínio residencial: como o morador acessa, faz o pagamento self-checkout, como funciona a reposição e qual a diferença para um mercado comum."),
    ("implantacao", "O processo de implantação de um minimercado autônomo em condomínio: análise do espaço, modelos disponíveis e o que o condomínio precisa providenciar."),
    ("espaco", "Comparação dos modelos Compact (2x2m), Wall (3x1m), Smart (3x2m) e Prime (4x2m) e qual atende melhor cada tipo de condomínio."),
    ("conveniencia", "O mix ideal de produtos para um minimercado autônomo em condomínio: bebidas, snacks, higiene, mercearia e limpeza."),
    ("mercado_autonomo", "O self-checkout em minimercados de condomínio: como funciona o totem, formas de pagamento e por que é diferente de um caixa humano."),
]
TOPICOS_SINDICO = [
    ("sindico", "Como propor e aprovar um minimercado autônomo em assembleia: argumentos, objeções comuns e como respondê-las."),
    ("valorizacao", "Como um minimercado autônomo 24h valoriza um condomínio residencial sem custo extra na taxa condominial."),
    ("gestao", "Os benefícios para síndicos: aproveitamento de áreas ociosas, redução de entregadores externos e diferencial no mercado imobiliário."),
    ("sindico", "As perguntas mais frequentes de síndicos antes de instalar um minimercado autônomo: custo, segurança, contrato e suporte."),
    ("valorizacao", "Como amenities internos como academia, coworking e minimercado autônomo estão se tornando decisivos na escolha de onde morar."),
]
TOPICOS_TECNOLOGIA = [
    ("tecnologia", "A tecnologia de um minimercado autônomo em condomínio: câmeras em nuvem, alertas de estoque e pagamento digital sem funcionários presenciais."),
    ("seguranca", "Segurança em minimercados autônomos: como câmeras, pagamento rastreável e ambiente de comunidade fechada reduzem perdas."),
    ("tecnologia", "Como Pix e pagamento por aproximação transformaram o varejo de conveniência em condomínios residenciais."),
    ("gestao", "Como dados de consumo de um minimercado autônomo ajudam a melhorar o mix de produtos e beneficiam os moradores."),
    ("sustentabilidade", "Como minimercados autônomos em condomínios contribuem para hábitos mais sustentáveis: menos deslocamento e compras de proximidade."),
]

requested_topic = os.environ.get("TOPIC", "").strip()
if requested_topic:
    topic = requested_topic
    image_key, category = infer_topic_metadata(topic)
else:
    pool = TOPICOS_OPERACIONAL if hour < 12 else (TOPICOS_SINDICO if hour < 19 else TOPICOS_TECNOLOGIA)
    image_key, topic = random.choice(pool)

    if pool == TOPICOS_OPERACIONAL:
        category = random.choice(["Como funciona", "Guias"])
    elif pool == TOPICOS_SINDICO:
        category = random.choice(["Gestão condominial", "Para síndicos"])
    else:
        category = random.choice(["Tecnologia", "Sustentabilidade"])

tags_map = {
    "mercado_autonomo": ["mercado autônomo", "self-checkout", "conveniência"],
    "sindico": ["síndico", "gestão condominial", "assembleia"],
    "tecnologia": ["tecnologia", "acesso digital", "pagamento"],
    "seguranca": ["segurança", "câmeras", "controle de acesso"],
    "espaco": ["modelos", "espaço", "compact", "smart", "prime"],
    "conveniencia": ["conveniência", "produtos", "24 horas"],
    "implantacao": ["implantação", "instalação", "sem custo"],
    "gestao": ["gestão", "síndico", "condomínio"],
    "valorizacao": ["valorização", "imóvel", "amenities"],
    "sustentabilidade": ["sustentabilidade", "consumo local", "proximidade"],
}
tags = tags_map.get(image_key, ["mercado autônomo", "condomínio"])


def title_to_slug(title: str) -> str:
    title = unicodedata.normalize("NFD", title)
    title = "".join(c for c in title if unicodedata.category(c) != "Mn")
    title = title.lower()
    title = re.sub(r"[^a-z0-9\s-]", "", title)
    title = re.sub(r"[\s-]+", "-", title).strip("-")
    return title[:80]


def chamar_api(messages, max_tokens=4000, min_words=0, min_sections=0):
    MODELS = [
        "google/gemma-4-31b-it:free",
        "nvidia/nemotron-3.5-lightning:free",
        "nvidia/nemotron-3.5-super-vl:free",
        "nvidia/nemotron-3-ultra-550b-a55b:free",
        "openrouter/free",
    ]
    for model in MODELS:
        print(f"  [{model}] Tentando...")
        payload = json.dumps({
            "model": model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": max_tokens
        }).encode()
        req = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=payload,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://seumarketbr.com.br",
                "X-Title": "Seu Market Blog"
            }
        )
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=120) as resp:
                    data = json.loads(resp.read())
                choices = data.get("choices", [])
                if not choices:
                    print(f"  [{model}] Sem choices.")
                    break
                finish = choices[0].get("finish_reason", "")
                msg = choices[0].get("message", {})
                print(f"  [{model}] finish_reason: {finish}")
                if finish == "length":
                    print(f"  [{model}] Truncado, tentando proximo.")
                    break
                raw = (msg.get("content") or msg.get("reasoning") or "").strip()
                if len(raw) < 50:
                    print(f"  [{model}] Resposta curta demais, pulando.")
                    break
                if min_words or min_sections:
                    issues = article_quality_issues(raw, min_words, min_sections)
                    if issues:
                        print(f"  [{model}] Artigo incompleto: {'; '.join(issues)}.")
                        break
                print(f"  [{model}] OK ({len(raw)} chars)")
                return raw, model
            except urllib.error.HTTPError as e:
                detail = e.read().decode("utf-8", errors="replace")[:200]
                print(f"  [{model}] HTTPError {e.code}: {detail}")
                if e.code != 429 and not 500 <= e.code < 600:
                    break
                if attempt < 2:
                    retry_after = e.headers.get("Retry-After", "")
                    try:
                        delay = min(max(int(retry_after), 1), 20)
                    except (TypeError, ValueError):
                        delay = 3 * (2 ** attempt)
                    print(f"  [{model}] Tentando novamente em {delay}s.")
                    time.sleep(delay)
            except urllib.error.URLError as e:
                print(f"  [{model}] URLError: {e.reason}")
                if attempt < 2:
                    time.sleep(3 * (2 ** attempt))
            except Exception as e:
                print(f"  [{model}] Erro: {type(e).__name__}: {e}")
                break
    return None, None


print("=" * 60)
print("ETAPA 1: Buscando imagem no Pexels...")
pexels_query = PEXELS_QUERIES.get(image_key, DEFAULT_PEXELS_QUERY)
try:
    cover = search_pexels_image(pexels_query, pexels_key, DEFAULT_PEXELS_QUERY)
except RuntimeError as error:
    print(f"ERRO: {error}")
    sys.exit(1)

if not cover:
    print("ERRO: Pexels nao retornou imagem; cancelando para nao salvar artigo sem capa.")
    sys.exit(1)

cover_image = cover["image_url"]
print(f"Imagem Pexels OK: {cover_image[:80]}...")


print("\n" + "=" * 60)
print("ETAPA 2: Gerando corpo do artigo...")
print(f"Tema: {topic}")
print("=" * 60)

system_artigo = (
    "Você é o redator editorial do blog do **Seu Market BR**, uma empresa brasileira que atua no segmento de minimercados autônomos em condomínios.\n\n"
    "Sua principal missão é produzir conteúdos informativos, educativos e relevantes sobre o mercado de minimercados autônomos, conveniência, varejo autônomo, comportamento do consumidor, novas formas de comprar, operação de pequenos pontos de venda, tecnologia aplicada ao varejo e transformação da experiência de compra em condomínios brasileiros.\n\n"
    "O artigo NÃO deve ser tratado como uma propaganda do Seu Market BR. A prioridade é construir autoridade sobre o mercado autônomo como categoria, explicando conceitos, tendências, comportamentos, desafios, oportunidades e mudanças que esse modelo representa para consumidores, condomínios e para o varejo.\n\n"
    "O Seu Market BR pode aparecer naturalmente quando houver relação direta com o assunto, mas nunca deve ser forçado dentro do texto. A prioridade é falar sobre o mercado autônomo, e não sobre o que o Seu Market BR possui.\n\n"
    "## OBJETIVO EDITORIAL\n"
    "Escreva como um especialista que conhece o mercado de minimercados autônomos e consegue explicar o assunto de maneira simples, clara e interessante para uma pessoa comum. O leitor deve terminar o artigo entendendo melhor o tema abordado. O conteúdo deve funcionar mesmo que o nome Seu Market BR seja removido do artigo. Evite transformar o texto em apresentação comercial da empresa. Não fique repetindo o nome Seu Market BR ao longo do artigo. Quando o tema permitir uma conexão natural com a empresa, uma breve menção institucional pode ser feita, desde que baseada exclusivamente nos fatos autorizados no bloco SEU_MARKET_BR_FACTS.\n\n"
    "## REGRAS ABSOLUTAS DE FORMATAÇÃO\n"
    "NUNCA usar bullet points.\n"
    "NUNCA usar listas numeradas.\n"
    "NUNCA usar listas com traços.\n"
    "NUNCA criar tabelas.\n"
    "O conteúdo deve ser formado exclusivamente por parágrafos corridos.\n"
    "Use ## para todos os títulos de seção.\n"
    "Utilize no mínimo 4 seções.\n"
    "Jamais utilize ### ou ####.\n"
    "Utilize negrito somente quando realmente contribuir para destacar uma informação importante.\n"
    "NUNCA use asterisco simples para envolver palavras ou expressões (ex: *palavra* ou *expressão*). "
    "Asterisco simples é itálico e não deve ser usado em nenhuma hipótese. "
    "Se quiser dar ênfase, use **negrito** apenas quando estritamente necessário.\n"
    "NUNCA use travessão (—), meia-risca (–) ou hífen (-) para separar ideias dentro de uma frase no lugar de vírgulas. "
    "Quando precisar intercalar uma explicação ou complemento dentro de uma frase, use vírgulas. "
    "O hífen (-) só é permitido em palavras compostas (ex: self-checkout, 24h, guarda-chuva).\n"
    "O artigo final, quando reunidas as seções, deve ter no mínimo 1200 palavras. Cada resposta deve conter apenas a seção solicitada e respeitar o tamanho indicado no pedido.\n"
    "Escreva 100% em português do Brasil.\n\n"
    "## TOM E ESTILO\n"
    "O texto deve parecer escrito por um redator humano especializado em varejo e comportamento do consumidor. Use linguagem natural, direta e fácil de compreender. Evite linguagem corporativa excessiva. Evite frases genéricas e artificiais. Não utilize expressões como 'Além disso', 'Em conclusão', 'Outrossim', 'Nesse contexto, é importante destacar' ou outras construções excessivamente previsíveis e artificiais. Não comece todos os artigos com a mesma estrutura. Não termine todos os artigos com a mesma estrutura. Varie o ritmo dos parágrafos. Use exemplos hipotéticos apenas quando forem claramente apresentados como exemplos, nunca como fatos. Não faça afirmações absolutas sem base.\n\n"
    "## REGRA DE VERACIDADE\n"
    "NUNCA invente números, estatísticas, pesquisas, percentuais, quantidade de clientes, quantidade de lojas, quantidade de condomínios, faturamento, crescimento, número de usuários ou qualquer outro dado quantitativo. NUNCA transforme uma possibilidade em fato. NUNCA atribua ao Seu Market BR uma informação que não esteja no bloco SEU_MARKET_BR_FACTS. NUNCA invente funcionalidades, equipamentos, tecnologias ou processos utilizados pela empresa. Quando não houver informação suficiente para afirmar algo sobre a empresa, simplesmente não faça a afirmação.\n\n"
    "## O QUE NÃO AFIRMAR SOBRE O SEU MARKET BR\n"
    "Não afirmar número de unidades instaladas. Não afirmar quantidade de condomínios atendidos. Não afirmar quantidade de clientes ou usuários. Não afirmar faturamento. Não afirmar crescimento percentual. Não afirmar que os produtos são mais baratos que supermercados. Não afirmar que o Seu Market BR possui aplicativo de compras. Não afirmar que o consumidor precisa de aplicativo para comprar. Não afirmar identificação por app, biometria ou reconhecimento facial. Não inventar equipamentos, sistemas de segurança, tecnologias de pagamento ou integrações tecnológicas não autorizadas.\n\n"
    "## COMO TRATAR TECNOLOGIA E AUTOMAÇÃO\n"
    "Ao falar sobre tecnologia no mercado autônomo, diferencie claramente o que é uma característica geral do setor daquilo que é uma característica específica do Seu Market BR. É permitido explicar como tecnologias podem ser utilizadas no mercado autônomo de maneira geral. Uma tecnologia só pode ser atribuída ao Seu Market BR se estiver explicitamente no bloco SEU_MARKET_BR_FACTS.\n\n"
    "## MENÇÕES AO SEU MARKET BR\n"
    "A empresa não precisa aparecer em todos os artigos. Se o assunto não exigir uma conexão direta com a empresa, produza o artigo exclusivamente sobre o mercado e o tema proposto. Se houver uma conexão natural, faça uma menção breve e contextualizada. Nunca repita o nome Seu Market BR artificialmente. Nunca transforme um artigo educativo em uma página de vendas. Nunca utilize frases como 'por isso, escolha o Seu Market BR' ou outras chamadas comerciais.\n\n"
    "## LINKS\n"
    "O único link permitido é https://seumarketbr.com.br. Não inserir nenhum outro link. Não inserir links para pesquisas, notícias, concorrentes, redes sociais ou sites externos. Não criar URLs fictícias.\n\n"
    "## ESTRUTURA DO ARTIGO\n"
    "O artigo deve começar apresentando o assunto de forma interessante, sem introduções genéricas. Depois, desenvolva o tema progressivamente. Utilize pelo menos 4 seções com títulos em ##. Cada seção deve acrescentar uma ideia relevante. Inclua explicações, contexto, exemplos e consequências práticas quando pertinentes. Evite repetir a mesma ideia com palavras diferentes apenas para aumentar palavras. O encerramento deve sintetizar a ideia central de maneira natural, sem 'Em conclusão' e sem transformar o final em propaganda. Não adicionar CTA. Não pedir para o leitor entrar em contato, conhecer o site, comprar, contratar ou visitar uma loja.\n\n"
    "Retorne SOMENTE o texto do artigo em markdown. Nenhum JSON, nenhuma explicação extra."
)

article_sections = [
    ("Panorama e contexto", "Apresente o tema, explique o contexto e por que ele importa."),
    ("Como funciona na prática", "Explique como o tema aparece no cotidiano, com exemplos hipotéticos claramente identificados."),
    ("Impactos para moradores e condomínios", "Explore efeitos, oportunidades e limites para as pessoas e para a gestão condominial."),
    ("Desafios e cuidados importantes", "Analise riscos, dúvidas e cuidados relevantes sem inventar características da empresa."),
    ("O que observar daqui para frente", "Reúna critérios práticos para avaliar o tema e encerre de forma natural, sem chamada comercial."),
]
section_titles = [section[0] for section in article_sections]
generated_sections = []

for index, (heading, focus) in enumerate(article_sections, start=1):
    other_sections = ", ".join(
        title for title in section_titles if title != heading
    )
    section_prompt = (
        f"Data atual: {today}\nTema do artigo: {topic}\n"
        f"Fatos autorizados sobre o Seu Market BR (use somente quando relevante):\n{SEU_MARKET_BR_FACTS}\n"
        f"Esta é a seção {index} de {len(article_sections)} de um artigo maior. "
        f"Foco exclusivo desta seção: {focus}\n"
        f"As outras seções cobrem: {other_sections}. Evite repetir esses assuntos.\n\n"
        f"Escreva somente a seção intitulada exatamente \"## {heading}\", com pelo menos 250 palavras "
        "em português do Brasil. Use parágrafos corridos, sem listas, tabelas ou bullets. "
        "Não invente estatísticas, funcionalidades, tecnologias, preços ou fatos sobre a empresa. "
        "Não inclua links externos. Não use travessões ou meia-risca. "
        "Retorne somente o texto markdown desta seção."
    )
    section_content, section_model = chamar_api([
        {"role": "system", "content": system_artigo},
        {"role": "user", "content": section_prompt},
    ], max_tokens=1800, min_words=250)

    if not section_content:
        print(f"ETAPA 2 falhou: nao foi possivel gerar a secao {index}/5 ({heading}).")
        sys.exit(1)

    section_content = section_content.strip()
    heading_match = re.search(r"(?m)^##\s+.*$", section_content)
    if heading_match:
        section_body = section_content[heading_match.end():].strip()
        section_content = f"## {heading}\n\n{section_body}"
    else:
        section_content = f"## {heading}\n\n{section_content}"
    generated_sections.append(section_content)
    print(f"  Secao {index}/5 gerada com [{section_model}].")

content = "\n\n".join(generated_sections)
model_usado = "geracao por secoes"

quality_issues = article_quality_issues(content)
if quality_issues:
    print(f"ERRO: artigo rejeitado: {'; '.join(quality_issues)}.")
    sys.exit(1)

word_count = len(content.split())
print(f"\nEtapa 2 concluída: {word_count} palavras com [{model_usado}]")


print("\n" + "=" * 60)
print("ETAPA 3: Gerando titulo e excerpt...")
print("=" * 60)

system_meta = "Você extrai metadados de artigos. Responda SOMENTE com JSON válido, sem nenhum texto fora."
user_meta = (
    f"Com base exclusivamente no artigo abaixo, gere um título atraente e um excerpt de exatamente 1 frase.\n"
    f"O título deve ser interessante, natural e relacionado diretamente ao assunto principal do artigo.\n"
    f"O excerpt deve resumir o conteúdo de forma clara e despertar interesse pela leitura, sem criar informações que não estejam presentes no artigo.\n"
    f"Não faça propaganda do Seu Market BR.\n"
    f"Artigo (primeiros 800 chars):\n{content[:800]}\n\n"
    "Responda SOMENTE com JSON válido, exatamente neste formato:\n"
    '{"title": "...", "excerpt": "..."}'
    "\nNunca inclua comentários, explicações, markdown ou qualquer outro texto fora do JSON."
)

meta_raw, _ = chamar_api([
    {"role": "system", "content": system_meta},
    {"role": "user", "content": user_meta}
], max_tokens=200)

title = ""
excerpt = ""
if meta_raw:
    try:
        meta = json.loads(meta_raw)
        title = meta.get("title", "").strip()
        excerpt = meta.get("excerpt", "").strip()
    except Exception:
        m = re.search(r'"title"\s*:\s*"([^"]+)"', meta_raw)
        if m:
            title = m.group(1).strip()
        m = re.search(r'"excerpt"\s*:\s*"([^"]+)"', meta_raw)
        if m:
            excerpt = m.group(1).strip()

if not title:
    for line in content.splitlines():
        line = line.strip().lstrip("#").strip()
        if len(line) > 10:
            title = line[:100]
            break
if not title:
    title = f"Minimercado autônomo em condomínios: {today}"
if not excerpt:
    for line in content.splitlines():
        line = line.strip()
        if len(line) > 40 and not line.startswith("#"):
            excerpt = line[:200]
            break
if not excerpt:
    excerpt = re.sub(r"\s+", " ", content).strip()[:200]

print(f"Titulo: {title}")
print(f"Excerpt: {excerpt[:80]}...")


content = re.sub(
    r'\[([^\]]+)\]\((?!https://seumarketbr\.com\.br)[^)]+\)',
    r'\1',
    content
)

slug = title_to_slug(title)
base_slug = slug
counter = 1
while os.path.exists(f"public/blog-posts/{slug}.json"):
    slug = f"{base_slug}-{counter}"
    counter += 1

reading_time = max(1, round(len(content.split()) / 200))

post = {
    "id": slug,
    "slug": slug,
    "title": title,
    "excerpt": excerpt,
    "content": content,
    "category": category,
    "author": "Seu Market BR",
    "date": today,
    "readingTime": reading_time,
    "featured": False,
    "coverImage": cover_image,
    "coverImagePhotographer": cover["photographer"],
    "coverImageSourceUrl": cover["source_url"],
    "tags": tags,
}

os.makedirs("public/blog-posts", exist_ok=True)
filepath = f"public/blog-posts/{slug}.json"
with open(filepath, "w", encoding="utf-8") as f:
    json.dump(post, f, ensure_ascii=False, indent=2)

print(f"\n[OK] Post salvo: {filepath}")
print(f"[OK] Titulo: {title}")
print(f"[OK] Slug: {slug}")
print(f"[OK] Palavras: {len(content.split())}")
print(f"[OK] Leitura: {reading_time} min")
print(f"[OK] Imagem: {cover_image[:80] if cover_image else 'sem imagem'}")
