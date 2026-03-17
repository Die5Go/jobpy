from sqlalchemy import Column, JSON, Integer, Boolean, String, Float, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class Job(Base):
    __tablename__ = 'jobs'

    id           = Column(Integer, primary_key=True)
    title        = Column(String, nullable=False)
    company      = Column(String, nullable=False)
    location     = Column(String)
    description  = Column(String)
    url          = Column(String, unique=True)
    source       = Column(String)
    remote       = Column(Boolean, default=False)
    tags         = Column(JSON, default=list)
    job_type     = Column(String)
    published_at = Column(String)
    scraped_at   = Column(DateTime, default=datetime.utcnow)
    match_score  = Column(Float, default=0.0)

    def __repr__(self):
        return f"<Job(title='{self.title}', company='{self.company}')>"