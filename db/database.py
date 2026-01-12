# db/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.air_quality import Base

DATABASE_URL = "sqlite:///air_quality.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)
