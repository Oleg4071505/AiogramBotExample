from src.config import cfg

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


DATABASE_URL = cfg.get_db_url()
engine = create_async_engine(DATABASE_URL)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)


def connection(method):
    async def wrapper(*args, **kwargs):
        async with async_session_maker() as session:
            try:
                return await method(*args, session=session, **kwargs)
            except:
                await session.rollback()
                raise
            finally:
                await session.close()
    return wrapper