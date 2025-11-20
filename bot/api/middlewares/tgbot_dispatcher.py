from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp, Receive, Scope, Send

from bot.infrastructure.database.db_container import Container

from bot.infrastructure.database.models import User, UserContest
from bot.infrastructure.database.repositories import UserRepository, UserContestRepository
from bot.infrastructure.database.services import UserService, UserContestService

from bot import dp, bot

class TGDispatcherMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        request.state.tg_dispatcher = dp
        request.state.tg_bot = bot
        response = await call_next(request)
        return response