from aiogram.utils.i18n import gettext as _
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from src.bot.keyboards.base import BaseKeyboard


class AdminKeyboard(BaseKeyboard):
    prefix = "admin"

    def main(self) -> InlineKeyboardMarkup:
        kb_list = [
            [InlineKeyboardButton(text=_("Analytic BTN"), callback_data="analytics")]
        ]

        return InlineKeyboardMarkup(
            inline_keyboard=kb_list
        )