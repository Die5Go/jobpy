from sqlalchemy import create_engine
from database.models import Base
import os

DB_PATH = "sqlite:///data/jobs.db"
engine = create_engine(DB_PATH)

def init_db():
    Base.metadata.create_all(engine)
    print("banco de dados inicializado em data/jobs.db")

if __name__ == "__main__":
    init_db()