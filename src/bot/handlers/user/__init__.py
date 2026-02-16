from aiogram.filters import CommandStart, Command
from aiogram import Router

from .commands import cmd_start, cmd_get_my_id

user_router = Router()

user_router.message.register(cmd_start, CommandStart())
user_router.message.register(cmd_get_my_id, Command("getmyid"))