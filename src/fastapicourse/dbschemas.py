from sqlalchemy import func, create_engine
from sqlalchemy.orm import registry, Mapped, mapped_column
from datetime import datetime
from os import environ

engine = create_engine(
    environ.get("DATABASE_DIALECT")
)

registro = registry()

@registro.mapped_as_dataclass
class UserDatabase:
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(init=False, primary_key=True)
    username : Mapped[str] = mapped_column(unique=True)
    email : Mapped[str] = mapped_column(unique=True)
    password : Mapped[str]
    created_at : Mapped[datetime] = mapped_column(init=False, server_default=func.now())