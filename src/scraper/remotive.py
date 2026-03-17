import httpx
from typing import List, Dict
from loguru import logger
from scraper.base import BaseScraper

class RemotiveScraper(BaseScraper):
    """
    Remotive tem uma API REST pública e gratuita.
    Documentação: https://remotive.com/api
    Não precisa de API key, não precisa de login. Só GET.
    """

    BASE_URL = "https://remotive.com/api/remote-jobs"

    def fetch_jobs(self, keywords: str, location: str = "") -> List[Dict]:

        params = {
            "search": keywords,
            "limit": 100,
        }

        logger.info(f"Buscando no Remotive: '{keywords}'")

        try:
            response = httpx.get(
                self.BASE_URL,
                params=params,
                timeout=15.0
            )

            response.raise_for_status()

        except httpx.TimeoutException:
            logger.error("Timeout ao acessar Remotive - API demorou demais")
            return []
        except httpx.HTTPStatusError as e:
            logger.error(f"Remotive retornou erro HTTP: {e.response.status_code}")
            return []
        except httpx.RequestError as e:
            logger.error(f"Erro de rede ao acessar Remotive: {e}")
            return []
        
        data = response.json()

        raw_jobs: List[Dict] = data.get("jobs", [])
        logger.info(f"Remotive retornou {len(raw_jobs)} vagas")

        jobs = []
        for job in raw_jobs:
            normalized = self._normalize(job)
            if normalized:
                jobs.append(normalized)

        logger.info(f"Normalizadas: {len(jobs)} vagas válidas")
        return jobs
    
    def _normalize(self, raw: Dict) -> Dict | None:
        
        title = raw.get("title", "").strip()
        url = raw.get("url", "").strip()
        if not title or not url:
            return None
        
        description_html = raw.get("description", "")
        description = self._strip_html(description_html)

        return {
            "title": title,
            "company": raw.get("company_name", "Empresa não informada"),
            "location": raw.get("candidate_required_location", "Remote"),
            "url": url,
            "description": description,
            "tags": raw.get("tags", []),
            "job_type": raw.get("job_type", ""),
            "source": "remotive",
            "remote": True,
            "published_at": raw.get("publication_date", ""),
        }
    
    def _strip_html(self, html: str) -> str:

        from html.parser import HTMLParser

        class _Stripper(HTMLParser):
            def __init__(self):
                super().__init__()
                self.parts = []

            def handle_data(self, data):
                self.parts.append(data)

        stripper = _Stripper()
        stripper.feed(html)

        return " ".join(stripper.parts).strip()