from aiogram.fsm.context import FSMContext
from aiogram.utils.i18n import gettext as _
from aiogram.types import Message

from src.bot.keyboards import admin_kb
from src.bot.utils import clear_other


async def cmd_admin(
    message: Message, 
    state: FSMContext
):
    await clear_other(state=state)
    
    markup = admin_kb.main()
    return await message.answer(_("Admin Welcome Message"), reply_markup=markup)