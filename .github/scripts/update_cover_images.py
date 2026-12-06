import glob
import json
import os
import sys

from image_search import search_pexels_image

PEXELS_API_KEY = os.environ.get("PEXELS_API_KEY", "")


def build_query(post: dict) -> str:
    tags = post.get("tags", [])
    if not isinstance(tags, list):
        tags = []
    topic = " ".join(
        [str(post.get("title", "")), str(post.get("category", ""))]
        + [str(tag) for tag in tags]
    ).lower()

    if any(term in topic for term in ("seguran", "câmera", "camera")):
        return "security cameras modern retail store"
    if any(term in topic for term in ("pagamento", "pix", "payment", "cartão")):
        return "digital contactless payment retail"
    if any(term in topic for term in ("sustent", "mobilidade", "deslocamento")):
        return "sustainable urban grocery shopping"
    if any(term in topic for term in ("dados", "data", "analytics", "estoque")):
        return "retail data analytics inventory"
    if any(term in topic for term in ("síndico", "sindico", "condomínio", "condominio")):
        return "modern condominium apartment building"
    if any(term in topic for term in ("tecnologia", "technology", "digital")):
        return "smart retail technology store"
    return "modern convenience store interior"


def find_missing_covers(post_files: list) -> list:
    missing_covers = []
    for filepath in post_files:
        with open(filepath, "r", encoding="utf-8") as file:
            post = json.load(file)
        if not isinstance(post, dict) or not post.get("slug"):
            continue
        if not str(post.get("coverImage", "")).strip():
            missing_covers.append((filepath, post))
    return missing_covers


def main():
    post_files = sorted(glob.glob("public/blog-posts/*.json"))
    missing_covers = find_missing_covers(post_files)

    if not missing_covers:
        print("Todos os artigos ja possuem imagem de capa.")
        return

    if not PEXELS_API_KEY:
        print("ERRO: Configure PEXELS_API_KEY em Settings > Secrets and variables > Actions.")
        sys.exit(1)

    updated = 0
    unmatched = 0
    for filepath, post in missing_covers:
        slug = post.get("slug") or os.path.splitext(os.path.basename(filepath))[0]
        query = build_query(post)
        print(f"\n[{slug}] Buscando: {query}")

        try:
            cover = search_pexels_image(query, PEXELS_API_KEY)
        except RuntimeError as error:
            print(f"ERRO: {error}")
            sys.exit(1)

        if not cover:
            print("  [SKIP] Nenhuma imagem encontrada; artigo continua sem alteracao.")
            unmatched += 1
            continue

        post["coverImage"] = cover["image_url"]
        post["coverImagePhotographer"] = cover["photographer"]
        post["coverImageSourceUrl"] = cover["source_url"]

        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(post, file, ensure_ascii=False, indent=2)

        print(f"  [OK] Credito: {cover['photographer']} / Pexels")
        updated += 1

    print(f"\nTotal atualizado: {updated}/{len(missing_covers)} artigos")
    print(f"Sem resultado: {unmatched}")


if __name__ == "__main__":
    main()
