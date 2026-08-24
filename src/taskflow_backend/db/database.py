from sqlalchemy import create_engine
from taskflow_backend.core.config import settings
from sqlalchemy.orm import Session, sessionmaker

engine = create_engine(
    url = settings.database_url
)

SessionLocal = sessionmaker(
    bind = engine,
    class_ = Session,
    autocommit = False,
    autoflush = False
)

def get_db():
    db = SessionLocal()
    
    try:
        yield db
    finally:
        db.close()