from abc import ABC

from aiogram.utils.i18n import gettext as _
from aiogram.utils.keyboard import KeyboardBuilder
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


class BaseKeyboard(ABC):
    prefix: str

    def back(
        self, 
        callback_data: str
    ) -> InlineKeyboardMarkup:
        builder = KeyboardBuilder()

        if callback_data.startswith("back:"):
            callback_data = f"{self.prefix}:{callback_data}"

        builder.row([InlineKeyboardButton(text=_("Back BTN"), callback_data=callback_data)])
        return builder.as_markup()