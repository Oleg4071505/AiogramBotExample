from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
   

async def clear_other(
    call: CallbackQuery = None, 
    state: FSMContext = None
) -> None:
    """Очищает состояние CallbackQuery и FSMContext"""
    if call:
        await call.answer()
    if state:
        await state.clear()