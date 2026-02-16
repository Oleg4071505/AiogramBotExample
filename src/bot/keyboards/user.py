from aiogram.utils.i18n import gettext as _
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from src.bot.keyboards.base import BaseKeyboard


class UserKeyboard(BaseKeyboard):
    prefix = "user"