from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column

database_dir = Path(__file__).resolve().parent / "data"
database_dir.mkdir(exist_ok=True)

engine = create_engine(f"sqlite:///{database_dir}/data.db", echo=True)
SessionLocal = sessionmaker(engine)

class Base(DeclarativeBase): 
    pass 

class DocRow(Base): 
    __tablename__ = "Documents"

    doc_id: Mapped[str] = mapped_column(primary_key=True)
    doc_path: Mapped[str]
    doc_status: Mapped[str]

Base.metadata.create_all(engine)
