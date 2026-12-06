import json
import random
from typing import Optional
import urllib.error
import urllib.parse
import urllib.request

PEXELS_SEARCH_URL = "https://api.pexels.com/v1/search"


def search_pexels_image(
    query: str, api_key: str, fallback_query: Optional[str] = None
) -> Optional[dict]:
    if not api_key:
        raise RuntimeError("PEXELS_API_KEY nao definida.")

    queries = [query]
    if fallback_query and fallback_query != query:
        queries.append(fallback_query)

    for search_query in queries:
        params = urllib.parse.urlencode({
            "query": search_query,
            "per_page": 15,
            "orientation": "landscape",
        })
        request = urllib.request.Request(
            f"{PEXELS_SEARCH_URL}?{params}",
            headers={
                "Authorization": api_key,
                "Accept": "application/json",
                "User-Agent": "SeuMarketBRBlog/1.0 (+https://www.seumarketbr.com.br)",
            },
        )

        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                data = json.loads(response.read())
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", errors="replace")[:200]
            if error.code in (401, 403, 429):
                advice = (
                    "Confira PEXELS_API_KEY."
                    if error.code in (401, 403)
                    else "Limite da API atingido; tente novamente mais tarde."
                )
                raise RuntimeError(f"Pexels HTTP {error.code}: {advice} {detail}") from error
            print(f"  [Pexels] HTTP {error.code} na busca '{search_query}': {detail}")
            continue
        except urllib.error.URLError as error:
            print(f"  [Pexels] Falha de rede na busca '{search_query}': {error.reason}")
            continue

        if not isinstance(data, dict):
            print(f"  [Pexels] Resposta inesperada na busca '{search_query}'.")
            continue

        photos = data.get("photos", [])
        if not isinstance(photos, list):
            print(f"  [Pexels] Resposta inesperada na busca '{search_query}'.")
            continue

        usable_photos = []
        for photo in photos:
            if not isinstance(photo, dict):
                continue
            sources = photo.get("src", {})
            if not isinstance(sources, dict):
                continue
            image_url = sources.get("landscape") or sources.get("large") or sources.get("original")
            if image_url:
                usable_photos.append({
                    "image_url": image_url,
                    "photographer": photo.get("photographer") or "Pexels",
                    "source_url": photo.get("url") or photo.get("photographer_url") or "https://www.pexels.com/",
                })

        if not usable_photos:
            print(f"  [Pexels] Nenhuma imagem para '{search_query}'.")
            continue

        return random.choice(usable_photos)

    return None
