import logging
from typing import Callable, Awaitable, Dict, Any
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

from bot.infrastructure.database.db_container import Container

from bot.infrastructure.database.models import User
from bot.infrastructure.database.repositories import UserRepository
from bot.infrastructure.database.services import UserService

logger = logging.getLogger(__name__)

class AddUserMiddleware(BaseMiddleware):
    
    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any],
    ) -> Any:        
        container = data.get("db_container")
        if container:
            user_id = data.get("event_from_user").id
            await container.user_service.add_in_system(user_id, None)
            logger.info(f"Вошел в бот user. id=user_id")

        return await handler(event, data)