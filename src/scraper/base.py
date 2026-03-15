from abc import ABC, abstractmethod
from typing import List, Dict

class BaseScraper(ABC):
    """
    Classe Abstrata para garantir que todos os scrapers sigam o mesmo padrão.
    """

    @abstractmethod
    def fetch_jobs(self, keywords: str, location: str) -> List[Dict]:
        pass