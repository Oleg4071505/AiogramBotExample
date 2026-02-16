from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.dao.database.base import Base


class User(Base):
    __tablename__ = "users"

    tg_id: Mapped[str] = mapped_column(String, unique=True)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[Optional[str]] = mapped_column(String, default=None, nullable=True)
    lang_code: Mapped[Optional[str]] = mapped_column(String, default=None, nullable=True)