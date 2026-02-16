from aiogram.fsm.context import FSMContext
from aiogram.utils.i18n import gettext as _
from aiogram.types import Message

from src.bot.utils import clear_other


async def cmd_start(
    message: Message, 
    state: FSMContext
):
    await clear_other(state=state)
    return await message.answer(_("User Welcome Message"))