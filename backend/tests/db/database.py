from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.tests.db import settings


test_engine = create_engine(settings.db_url)
SessionLocal = sessionmaker(bind=test_engine, autoflush=False, autocommit=False)
