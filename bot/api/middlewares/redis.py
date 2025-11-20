from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp, Receive, Scope, Send

from config import settings
from bot.infrastructure.cache.redis_manager import RedisManager

class RedisMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):

        async with RedisManager(url=settings.redis.url, ttl=300, prefix="telegram_id") as redis:
            request.state.redis = redis
            response = await call_next(request)
            return response