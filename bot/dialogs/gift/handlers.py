import logging
from datetime import datetime
from aiogram.types import CallbackQuery, Message, InputMediaPhoto, InlineKeyboardMarkup, InlineKeyboardButton

from aiogram_dialog import DialogManager, StartMode, ShowMode
from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog import ShowMode

from bot.dialogs.gift.states import GiftSG
from bot.infrastructure.utils.qr_code_gen import generate_qr
from bot.infrastructure.utils.subs.check_sub import is_sub_tg_channel, is_sub_ok, is_sub_rutube, update_sub_db
from bot.infrastructure.external.vk import vk_group_is_member
from bot.infrastructure.external.ok import ok_get_access, ok_group_is_member
from bot.utils.contest1_data import contest_extra_field, get_default_contest_id
import uuid 

from config import settings

logger = logging.getLogger(__name__)

async def join__handler(callback: CallbackQuery, __: Button, dialog_manager: DialogManager):
    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")
    
    await db_container.user_contest_service.join_contest(
        telegram_id=callback.from_user.id, 
        contest_id=get_default_contest_id(), 
        extra=contest_extra_field()
    )
    await session.commit()
    await dialog_manager.switch_to(state=GiftSG.main)
    
    bot = dialog_manager.middleware_data.get("bot")
    bot = await bot.get_me()
    generate_qr(link=f"https://t.me/{bot.username}?start={callback.from_user.id}", path=f"bot/assets/qr_codes/{callback.from_user.id}")
    logger.info("В конкурсе участвует новый user. id={callback.from_user.id}")


def __to_page_sub(is_vk_sub, is_tg_sub, is_ok_sub, is_rutube_sub):
    if not is_tg_sub:
        return GiftSG.tg_sub_menu
    if not is_vk_sub:
        return GiftSG.vk_sub_menu
    if not is_ok_sub:
        return GiftSG.ok_sub_menu
    if not is_rutube_sub:
        return GiftSG.rutube_sub_menu
    return GiftSG.referal
    
async def main__check_updates_handler(callback: CallbackQuery, __: Button, dialog_manager: DialogManager):
    dialog_manager.dialog_data["clicked_check"] = False
    bot = dialog_manager.middleware_data.get("bot")
    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")

    usr_contest = await db_container.user_contest_service.user_contest_repo.get_member_by_contest_id(
        telegram_id=callback.from_user.id, 
        contest_id=get_default_contest_id()
    )

    is_tg_sub = await is_sub_tg_channel(callback.from_user.id, bot)
    is_vk_sub = False
    is_ok_sub = usr_contest.extra.get("ok_sub")
    user = await db_container.user_service.user_repo.get(callback.from_user.id)
    if user:
        is_vk_sub = await vk_group_is_member(settings.vk.channel_id, settings.vk.channel_token, user.vk_user_id)
        await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "vk_sub", is_vk_sub)

        # ok_access_token = await ok_get_access(user.ok_refresh, settings.ok.client_id, settings.ok.client_secret)
        # if ok_access_token:
        #     is_ok_sub = await ok_group_is_member(
        #         access_token=ok_access_token,
        #         application_secret_key=settings.ok.client_secret,
        #         application_public_key=settings.ok.client_public,
        #         group_id=settings.ok.group_id,
        #         ok_user_id=user.ok_user_id
        #     )
        # await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "ok_sub", is_ok_sub)
    
    is_rutube_sub = await is_sub_rutube(usr_contest)
    await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "tg_sub", is_tg_sub)

    await dialog_manager.switch_to(state=__to_page_sub(is_vk_sub, is_tg_sub, is_ok_sub, is_rutube_sub))
    
    
async def suscription__check_tg_chnl_handler(callback: CallbackQuery, __: Button, dialog_manager: DialogManager):
    bot = dialog_manager.middleware_data.get("bot")
    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")
    sub = await is_sub_tg_channel(callback.from_user.id, bot)
    if sub:
        await callback.answer("✅ Cпасибо за подписку! Теперь у вас больше шансов победить! 😎", show_alert=True)
        await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "tg_sub", True)
        logger.info("Подписался на вк user. id={callback.from_user.id}")
        dialog_manager.dialog_data["clicked_check"] = True
    else:
        await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "tg_sub", False)
        await callback.answer("❌ Вы ещё не подписались! Подпишитесь и попробуйте снова.", show_alert=True)
    
    

async def suscription__tmp_vk_handler(callback: CallbackQuery, __: Button, dialog_manager: DialogManager):
    bot = dialog_manager.middleware_data.get("bot")
    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")

    user = await db_container.user_service.user_repo.get(callback.from_user.id)
    if user:
        is_vk_sub = await vk_group_is_member(settings.vk.channel_id, settings.vk.channel_token, user.vk_user_id)
        await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "vk_sub", is_vk_sub)
        
        if is_vk_sub:
            await callback.answer("✅ Cпасибо за подписку! Теперь у вас больше шансов победить! 😎", show_alert=True)
            logger.info("Подписался на vk user. id={callback.from_user.id}")
            dialog_manager.dialog_data["clicked_check"] = True
            return
    await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "vk_sub", False)
    await callback.answer("❌ Вы ещё не подписались! Подпишитесь и попробуйте снова.", show_alert=True)

async def suscription__tmp_ok_handler(callback: CallbackQuery, __: Button, dialog_manager: DialogManager):
    bot = dialog_manager.middleware_data.get("bot")
    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")
    user = await db_container.user_service.user_repo.get(callback.from_user.id)
    if user:
        ok_access_token = await ok_get_access(user.ok_refresh, settings.ok.client_id, settings.ok.client_secret)
        if ok_access_token:
            is_ok_sub = await ok_group_is_member(
                access_token=ok_access_token,
                application_secret_key=settings.ok.client_secret,
                application_public_key=settings.ok.client_public,
                group_id=settings.ok.group_id,
                ok_user_id=user.ok_user_id
            )
            if is_ok_sub:
                await callback.answer("✅ Cпасибо за подписку! Теперь у вас больше шансов победить! 😎", show_alert=True)
                await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "ok_sub", True)
                logger.info("Подписался на ok user. id={callback.from_user.id}")
                dialog_manager.dialog_data["clicked_check"] = True
                return 
    await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "ok_sub", False)
    await callback.answer("❌ Вы ещё не подписались! Подпишитесь и попробуйте снова.", show_alert=True)

async def suscription__tmp_rutube_handler(callback: CallbackQuery, __: Button, dialog_manager: DialogManager):
    bot = dialog_manager.middleware_data.get("bot")
    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")
    
    vk_sub = True
    if vk_sub:
        await callback.answer("✅ Cпасибо за подписку! Теперь у вас больше шансов победить! 😎", show_alert=True)
        await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "rutube_sub", True)
        logger.info("Подписался на rutube user. id={callback.from_user.id}")
        dialog_manager.dialog_data["clicked_check"] = True
    else:
        await update_sub_db(db_container, session, callback.from_user.id, get_default_contest_id(), "rutube_sub", False)
        await callback.answer("❌ Вы ещё не подписались! Подпишитесь и попробуйте снова.", show_alert=True)


async def suscription__rutube_handler(message: Message, __: Button, dialog_manager: DialogManager):
    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")
    
    media_groups = dialog_manager.dialog_data.setdefault("media_groups", {})
    
    group_id = message.media_group_id

    if group_id not in media_groups:
        media_groups[group_id] = []
    media_groups[group_id].append(message.photo[-1].file_id)

    if len(media_groups[group_id]) >= 3:  
        key = uuid.uuid4().hex[:15]
        for i, fid in enumerate(media_groups[group_id]):
            file = await message.bot.get_file(fid)
            file_path = file.file_path
            destination = f"bot/assets/rutube_moderation/{i}_{message.from_user.id}_{key}.jpg"
            await message.bot.download_file(file_path, destination)

        for admin_id in settings.tgbot.admins:
            await message.bot.send_message(
                chat_id=admin_id,
                text="Новая модерация подписки Rutube. Посмотреть /rutube_moderation",
            )
        
        await dialog_manager.switch_to(state=GiftSG.main)
        await message.answer("Фото отправлены на модерацию!", show_alert=True)
        await db_container.rutube_moderation_repo.create(id=key, telegram_id=message.from_user.id)
        await session.commit()