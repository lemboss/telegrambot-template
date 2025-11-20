import logging
import asyncio
from contextlib import asynccontextmanager
from aiogram_dialog import setup_dialogs

from fastapi import FastAPI, Request, APIRouter
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

from config import settings
from bot import dp, bot, get_routers, register_middlewares
from bot.api import get_routers as get_http_routers, set_middleware

logger = logging.getLogger(__name__)

# async def main():
#     register_middlewares(dp)
#     dp.include_routers(*get_routers())

#     setup_dialogs(dp)
    
#     await bot.delete_webhook(drop_pending_updates=True)
#     await dp.start_polling(bot)
    

# if __name__ == '__main__':
#     try:
#         asyncio.run(main())
#     except (KeyboardInterrupt, SystemExit):
#         logger.error("Bot stopped!")
        
# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     register_middlewares(dp)
#     dp.include_routers(*get_routers())
#     setup_dialogs(dp)
    
#     webhook_url = settings.domain + "/webhook"
#     await bot.set_webhook(
#         url=webhook_url,
#         allowed_updates=dp.resolve_used_update_types(),
#         drop_pending_updates=False
#     )
#     logger.info(f"Webhook set to {webhook_url}")
#     yield
#     await bot.delete_webhook()

# app = FastAPI(lifespan=lifespan)
# for router in get_http_routers():
#     app.include_router(router)
# set_middleware(app)