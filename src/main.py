from sqlalchemy import create_engine
from database.models import Base
import os
from scraper.remotive import RemotiveScraper

DB_PATH = "sqlite:///data/jobs.db"
engine = create_engine(DB_PATH)

def init_db():
    Base.metadata.create_all(engine)
    print("banco de dados inicializado em data/jobs.db")

if __name__ == "__main__":

    scraper = RemotiveScraper()

    vagas = scraper.fetch_jobs(keywords="developer")

    for v in vagas[:5]:
        print(f"{v['title']} @ {v['company']} - {v['url']}")