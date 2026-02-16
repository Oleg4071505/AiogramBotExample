from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.bot.utils import clear_other


async def cmd_get_my_id(
    message: Message, 
    state: FSMContext
):
    await clear_other(state=state)
    return await message.answer(f"<b>Your user ID:</b> <code>{message.from_user.id}</code>")