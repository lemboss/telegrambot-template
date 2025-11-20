from typing import Callable, Awaitable, Dict, Any
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

from bot.infrastructure.database.db_container import Container
from bot.infrastructure.database import get_session
from bot.infrastructure.database.models import User, UserContest, RutubeModeration
from bot.infrastructure.database.repositories import UserRepository, UserContestRepository, RutubeModerationRepository
from bot.infrastructure.database.services import UserService, UserContestService

class DBContainerMiddleware(BaseMiddleware):
    
    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any],
    ) -> Any:
        async with get_session() as session:        
            container = Container(
                session,
                UserService,
                UserRepository,
                User,
                UserContestService,
                UserContestRepository,
                UserContest,
                RutubeModerationRepository,
                RutubeModeration
            )
        
        data.setdefault("db_container", container)
        
        return await handler(event, data)