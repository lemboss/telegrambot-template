from datetime import datetime

from ..repositories import UserRepository
from ..models import User

class UserService:
    
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo
        
    async def add_in_system(self, telegram_id: int, referer_id: int, username: str | None = None) -> User:
        user = await self.user_repo.get(telegram_id)
        if user:
            return user
        return await self.user_repo.create(id=telegram_id, referrer_id=referer_id, username=username)
    
    async def end_register_system(self, telegram_id: int, name: int, tel: str, registered_at: datetime) -> User | None:
        user: User = await self.user_repo.get(telegram_id)
        if user is None:
            return 
        user.name = name
        user.phone = tel
        user.registered_at = registered_at
        return user

    async def end_register_vk(self, telegram_id: int, vk_user_id: int) -> User | None:
        user: User = await self.user_repo.get(telegram_id)
        if user is None:
            return 
        user.vk_user_id = vk_user_id
        return user

    async def set_ok_user_id(self, telegram_id: int, ok_user_id: int) -> User | None:
        user: User = await self.user_repo.get(telegram_id)
        if user is None:
            return 
        user.ok_user_id = ok_user_id
        return user

    async def set_ok_refresh(self, telegram_id: int, token: int) -> User | None:
        user: User = await self.user_repo.get(telegram_id)
        if user is None:
            return 
        user.ok_refresh = token
        return user
    
    async def get_all_referers(self, telegram_id: int) -> list[User]:
        return await self.user_repo.get_all(referrer_id=telegram_id)