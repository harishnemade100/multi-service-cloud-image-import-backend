import os
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_USER = os.getenv("MYSQL_USER", "root")
DB_PASSWORD_RAW = os.getenv("MYSQL_ROOT_PASSWORD")
DB_PASSWORD = quote_plus(DB_PASSWORD_RAW) 
DB_NAME = os.getenv("MYSQL_DATABASE")
DB_HOST = os.getenv("MYSQL_HOST", "mysql")
PORT = os.getenv("MYSQL_PORT", 3306)

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{PORT}/{DB_NAME}"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=1800
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()
