from sqlalchemy import func, String, select
from sqlalchemy.orm import registry, Mapped, mapped_column
from http import HTTPStatus
from fastapi import HTTPException
from datetime import datetime
from .schemas import UserDBGet
from .settings import settings
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession



registro = registry()

engine = create_async_engine(settings.DATABASE_URL)





@registro.mapped_as_dataclass
class UserDatabase:
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(init=False, primary_key=True)
    username : Mapped[str] = mapped_column(String(50), unique=True)
    email : Mapped[str] = mapped_column(String(50), unique=True)
    password : Mapped[str] = mapped_column(String(255))
    created_at : Mapped[datetime] = mapped_column(init=False, server_default=func.now())





async def get_session():
    async with AsyncSession(engine, expire_on_commit = False) as session:
        yield session