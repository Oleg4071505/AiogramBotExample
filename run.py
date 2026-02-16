import asyncio

from loguru import logger

from src import bot, dp, i18n
from src.bot.handlers import admin_router, user_router

from aiogram.utils.i18n import ConstI18nMiddleware


async def bot_start():
    # middleware
    dp.update.middleware(middleware=ConstI18nMiddleware(locale="ru", i18n=i18n))
    # routers
    dp.include_routers(user_router, admin_router)
    # delete updates & start
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


async def bot_stop():
    await bot.session.close()


async def main():
    try:
        logger.debug("Бот запущен")
        await bot_start()
    except (asyncio.CancelledError, KeyboardInterrupt):
        logger.debug("Получен сигнал остановки (CTRL + C)")
    except Exception as e:
        logger.error(f"[M] Ошибка во время работы: {e}")
    finally:
        await bot_stop()


if __name__ == "__main__":
    asyncio.run(main())