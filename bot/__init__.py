__all__ = ("bot", "dp", "get_routers", "register_middlewares")

from aiogram.client.default import DefaultBotProperties
from aiogram.enums.parse_mode import ParseMode
from aiogram import Bot, Dispatcher
from bot.middlewares.add_in_user import AddUserMiddleware
from config import settings

from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.storage.redis import RedisStorage, DefaultKeyBuilder
from redis.asyncio import Redis

redis = Redis(host=settings.redis.host, port=settings.redis.port)
storage = RedisStorage(redis, key_builder=DefaultKeyBuilder(with_destiny=True))

bot = Bot(token=settings.tgbot.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher(storage=storage)

from bot.commands.main import start_router
from bot.dialogs.registration.dialogs import register_dialog

from bot.middlewares import *

def get_routers():
    return [
        start_router,
    ]
    

def register_middlewares(dp: Dispatcher):
    dp.update.middleware(DBContainerMiddleware())