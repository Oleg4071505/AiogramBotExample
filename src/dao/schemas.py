from uuid import UUID

from typing import Optional

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BasePydantic(BaseModel):
    id: Optional[UUID] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)


class UserSimplePydantic(BasePydantic):
    tg_id: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    lang_code: Optional[str] = None


class UserPydantic(UserSimplePydantic):
    pass