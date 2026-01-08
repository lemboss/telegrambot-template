import logging
from typing import Callable, Awaitable, Dict, Any
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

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
            username = data.get("event_from_user").username
            await container.user_service.add_in_system(
                telegram_id=user_id, 
                username=username, 
                referer_id=None, 
                aviable_songs=0
            )
            await container.session.commit()
        return await handler(event, data)