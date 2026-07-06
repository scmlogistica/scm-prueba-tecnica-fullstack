from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

OPERATORS = {
    "=": lambda c, v: c == v,
    "!=": lambda c, v: c != v,
    ">": lambda c, v: c > v,
    "<": lambda c, v: c < v,
    "like": lambda c, v: c.like(v),
    "in": lambda c, v: c.in_(v),
    "is null": lambda c, _: c.is_(None),
}


ALLOWED_FIELDS = {
    "id": Item.id,
    "sku": Item.sku,
    "warehouse_id": Item.warehouse_id,
    "status": Item.status,
    "created_at": Item.created_at,
}

class Base(DeclarativeBase):
    pass


engine = create_async_engine("sqlite+aiosqlite:///./dev.db")
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_session() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session
