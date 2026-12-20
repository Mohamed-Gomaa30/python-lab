from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Mapped, mapped_column

# Resolve the path from this file, not from wherever the app is started.
DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)

engine = create_engine(f"sqlite:///{DATA_DIR / 'data.db'}", echo=True)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase): 
    pass 

class ItemRow(Base): 

    __tablename__ = "items"
    key: Mapped[int] = mapped_column(primary_key=True)
    item: Mapped[str]

Base.metadata.create_all(engine)



