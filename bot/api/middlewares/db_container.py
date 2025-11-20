from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp, Receive, Scope, Send

from bot.infrastructure.database.db_container import Container

from bot.infrastructure.database.models import User, UserContest, RutubeModeration
from bot.infrastructure.database.repositories import UserRepository, UserContestRepository, RutubeModerationRepository
from bot.infrastructure.database.services import UserService, UserContestService

from bot.infrastructure.database import get_session

class DBContainerMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):

        async with get_session() as session:
            request.state.db_container = Container(session,
                UserService,
                UserRepository,
                User,
                UserContestService,
                UserContestRepository,
                UserContest,
                RutubeModerationRepository,
                RutubeModeration
            )
            response = await call_next(request)
            return response