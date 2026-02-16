from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.exceptions import NotFoundError
from src.dao.database import Base, connection

from typing import Generic, TypeVar, Type, List, Dict, Any

T = TypeVar("T", bound=Base)


class BaseDAO(Generic[T]):
    __abstract__ = True

    model: Type[T]

    @classmethod
    @connection
    async def create(
        cls,
        *,
        session: AsyncSession, 
        **data
    ) -> T:
        record = cls.model(**data)
        session.add(record)
        await session.commit()
        await session.refresh(record)
        return record

    @classmethod
    @connection
    async def bulk_create(
        cls, 
        data: List[Dict[str, Any]],
        *,
        session: AsyncSession
    ) -> List[T]:
        records = [cls.model(**obj) for obj in data]
        session.add_all(records)
        await session.commit()
        for record in records:
            await session.refresh(record)
        return records

    @classmethod
    @connection
    async def read(
        cls,
        session: AsyncSession,
        **filters
    ) -> T:
        query = select(cls.model).filter_by(**filters)
        result = await session.execute(query)
        record = result.scalars().first()
        if record is None:
            raise NotFoundError

        return record
    
    @classmethod
    @connection
    async def list(
        cls, 
        session: AsyncSession,
        **filters
    ) -> List[T]:
        query = select(cls.model)
        if filters:
            query = query.filter_by(**filters)

        result = await session.execute(query)
        records = result.scalars().all()

        if not records:
            raise NotFoundError

        return records

    @classmethod
    @connection
    async def update(
        cls,
        filters: Dict[str, Any],
        values: Dict[str, Any],
        *,
        session: AsyncSession
    ) -> T:
        query = select(cls.model).filter_by(**filters)
        result = await session.execute(query)
        record = result.scalars().first()
        if record is None:
            raise NotFoundError
        
        for field, value in values.items():
            setattr(record, field, value)
            
        await session.commit()
        await session.refresh(record)
        return record

    @classmethod
    @connection
    async def delete(
        cls,
        session: AsyncSession,
        **filters
    ) -> T:
        query = select(cls.model).filter_by(**filters)
        result = await session.execute(query)
        record = result.scalars().first()

        if record is None:
            raise NotFoundError
        
        await session.delete(record)
        await session.commit()
        return record

    @classmethod
    @connection
    async def count(
        cls,
        session: AsyncSession,
        **filters
    ) -> int:
        query = select(func.count()).select_from(cls.model)
        if filters:
            query = query.filter_by(**filters)

        return await session.scalar(query)