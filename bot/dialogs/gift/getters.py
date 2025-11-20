from aiogram.enums import ContentType
from aiogram_dialog import DialogManager
from aiogram_dialog.api.entities.media import MediaAttachment

from bot.utils.contest1_data import get_default_contest_id

from config import settings

async def getter_contest_media(**kwargs):
    return {
        "contest_pic": MediaAttachment(type=ContentType.PHOTO, path="bot/assets/Banner_TARAn_1.png"),
    }
    
async def getter_sub_pages(dialog_manager, event_context, **kwargs):
    param_endpoint = f"?telegram_id={event_context.chat.id}"
    clicked = dialog_manager.dialog_data.get("clicked_check", False)
    return {
        "vk": settings.domain + "/vk" + param_endpoint,
        "tg": settings.tgbot.channel_url,
        "ok": settings.domain + "/ok" + param_endpoint,
        "rutube": "https://rutube.ru/channel/13910904/",
        "clicked": clicked
    }
    
async def getter_ticket(dialog_manager, event_context, **_):
    mv = dialog_manager.middleware_data
    db = mv.get("db_container")
    member = await db.user_contest_service.user_contest_repo.get_member_by_contest_id(
        telegram_id=event_context.chat.id, 
        contest_id=get_default_contest_id()
    )
    return {
        "ticket": member.id,
        "main_pic": MediaAttachment(type=ContentType.PHOTO, path="bot/assets/Banner_TARAn_1.png")
    }
    
async def getter_referal(dialog_manager, event_context, **_):
    mv = dialog_manager.middleware_data
    db = mv.get("db_container")
    bot = mv.get("bot")
    bot = await bot.get_me()
    members = await db.user_service.get_all_referers(event_context.chat.id)
    return {
        "count_refs": len(members),
        "bot": bot.username,
        "user_id": event_context.chat.id,
        "qr_code_pic": MediaAttachment(type=ContentType.PHOTO, path=f"bot/assets/qr_codes/{event_context.chat.id}.png")
    }
    
async def getter_subs(dialog_manager, event_context, **_):
    mv = dialog_manager.middleware_data
    db = mv.get("db_container")
    member = await db.user_contest_service.user_contest_repo.get_member_by_contest_id(
        telegram_id=event_context.chat.id, 
        contest_id=get_default_contest_id()
    )
    vk_sub = member.extra.get("vk_sub")
    tg_sub = member.extra.get("tg_sub")
    ok_sub = member.extra.get("ok_sub")
    rutube_sub = member.extra.get("rutube_sub")
    subs = int(vk_sub) + int(tg_sub) + int(ok_sub) + int(rutube_sub)
    return {
        "vk_sub": not vk_sub,
        "tg_sub": not tg_sub,
        "ok_sub": not ok_sub,
        "rutube_sub": not rutube_sub,
        "subscriptions": subs,
        "max_point": True if subs == 4 else False
    }
    
    