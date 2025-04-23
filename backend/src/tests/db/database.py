from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.src.tests.db import settings


engine = create_engine(settings.db_url)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
