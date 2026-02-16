from aiogram import Router, F
from aiogram.filters import Command

from src.config import cfg

from .commands import cmd_admin

admin_router = Router()

rule = F.from_user.id.in_(cfg.ADMINS)
admin_router.callback_query.filter(rule)
admin_router.message.filter(rule)

admin_router.message.register(cmd_admin, Command("admin"))