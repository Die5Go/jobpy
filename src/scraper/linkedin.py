import httpx
from bs4 import BeautifulSoup
from typing import List, Dict
import time
from scraper.base import BaseScraper
from loguru import logger

class LinkedInScrapper(BaseScraper):
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        self.base_url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"

    def fetch_jobs(self, keywords: str, location: str) -> List[Dict]:
        params = {
            "keywords": keywords,
            "location": location,
            "start": 0
        }

        logger.info(f"Iniciando busco para: {keywords} em {location}")

        try:
            response = httpx.get(self.base_url, params=params, headers=self.headers, timeout=10.0)

            logger.debug(f"Status da Resposta: {response.status_code}")

            if response.status_code != 200:
                logger.error("O LinkedIn nos bloquou ou a página não existe.")
                return []

        except Exception as e:
            logger.error(f"Erro na requisição inicial: {e}")
            return []
        
        soup = BeautifulSoup(response.text, "html.parser")

        job_cards = soup.find_all("li")
        logger.debug(f"Quantidade de cartões encontrados: {len(job_cards)}")

        jobs = []
        for card in job_cards:
            try:
                title = card.find("h3", class_="base-search-card__title").text.strip()
                company = card.find("h4", class_="base-search-card__subtitle").text.strip()
                location_job = card.find("span", class_="job-search-card__location").text.strip()
                link = card.find("a", class_="base-card__full_link")["href"]

                description = self._get_description(link)

                jobs.append({
                    "title": title,
                    "company": company,
                    "location": location_job,
                    "url": link,
                    "description": description,
                    "source": "linkedin"
                })

                time.sleep(2)
            
            except Exception as e:
                continue

        return jobs

    def _get_description(self, job_url: str) -> str:
        try: 
            res = httpx.get(job_url, headers=self.headers, timeout=10.0)
            if res.status_code == 200:
                inner_soup = BeautifulSoup(res.text,"html.parser")
                desc_div = inner_soup.find("div", class_="description__text")
                return desc_div.get_text(separator=" ", strip=True) if desc_div else "Descrição não encontrada"
        except:
            return "Erro ao carregar descrição"
        return ""