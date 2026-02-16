from loguru import logger

from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.utils.i18n import I18n
from aiogram.enums import ParseMode
from aiogram import Bot, Dispatcher

# from src.filters import LogFilter
from src.config import cfg

# Bot init
bot = Bot(cfg.TELEGRAM_BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher(storage=MemoryStorage())
# Localization init
i18n = I18n(path="./src/bot/locales", default_locale="ru", domain="messages")
# Logs init
logger_config = {
    "format": cfg.FORMAT_LOG,
    "rotation": cfg.LOG_ROTATION,
}
logger.add(
    "./logs/main.log",
    **logger_config,
    # filter=LogFilter("[M]")
)