from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = URL.create(
    drivername = "postgresql+psycopg2",
    username = "product_user",
    password = "Yazra@5577",
    host = "localhost",
    port = 5432,
    database = "product_management_db"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit = False,
    autoflush = False,
    bind=engine
)

Base = declarative_base()