import os

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, mapped_column, MappedColumn, Mapped

from sqlalchemy import Integer, String
from sqlalchemy.dialects.postgresql import VARCHAR

POSTGRES_USER = os.getenv('POSTGRES_USER', 'user')
POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD', '147')
POSTGRES_DB = os.getenv('POSTGRES_DB', 'characters')
POSTGRES_HOST = os.getenv('POSTGRES_HOST', 'localhost')
POSTGRES_PORT = os.getenv('POSTGRES_PORT', '5431')

PG_DSN = f'postgresql+asyncpg://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}'

engine = create_async_engine(PG_DSN)
DbSession = async_sessionmaker(bind=engine, expire_on_commit=False)


class Base(DeclarativeBase, AsyncAttrs):
     type_annotation_map = {
        str: String().with_variant(VARCHAR(255), "postgresql"),
    }


class CharactersPeople(Base):
    __tablename__ = 'characters_people'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    birth_year: Mapped[str] = mapped_column(String(30), nullable=True)
    eye_color: Mapped[str] = mapped_column(String(70), nullable=True)
    gender: Mapped[str] = mapped_column(String(70), nullable=True)
    hair_color: Mapped[str] = mapped_column(String(70), nullable=True)
    homeworld: Mapped[str] = mapped_column(String(70), nullable=True)
    mass: Mapped[str] = mapped_column(String(70), nullable=True)
    name: Mapped[str] = mapped_column(String(70), nullable=True)
    skin_color: Mapped[str] = mapped_column(String(70), nullable=True)


async def init_orm():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def close_orm():
    await engine.dispose()
