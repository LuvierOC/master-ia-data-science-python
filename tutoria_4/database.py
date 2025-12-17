from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL ="mysql+pymysql://root:admin123@localhost:3307/productos.db"

engine = create_engine(DATABASE_URL, echo=True)

SesionLocal = sessionmaker(
    bind = engine
)

Base = declarative_base()