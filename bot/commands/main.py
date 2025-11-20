import logging
import os
from datetime import datetime
from aiogram import Router
from aiogram.filters import CommandStart, CommandObject, Command
from aiogram.types import Message, ChatMemberUpdated, BufferedInputFile, FSInputFile, InputMediaPhoto, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog import DialogManager, StartMode, ShowMode
from aiogram.filters.chat_member_updated import ChatMemberUpdatedFilter, MEMBER, KICKED

from bot.utils.contest1_data import get_default_contest_id
from bot.utils.menu_commands import set_default_commands, set_admin_commands, clear_all_commands
from config import settings
from bot.filters.admin import AdminFilter

logger = logging.getLogger(__name__)

router = Router()

@router.message(CommandStart())
async def start(message: Message, dialog_manager: DialogManager, db_container, command: CommandObject, bot):
    user_id = message.from_user.id
    
    await clear_all_commands(bot, user_id)
    if user_id in settings.tgbot.admins:
        await set_admin_commands(bot, user_id)
    else:
        await set_default_commands(bot)
    
    # прочитать deep link
    referer_id = int(command.args) if command.args and command.args.isdigit() and int(command.args) != user_id else None
    
    user = await db_container.user_service.add_in_system(telegram_id=user_id, username=message.from_user.username, referer_id=referer_id)
    member = await db_container.user_contest_service.user_contest_repo.get_member_by_contest_id(
        telegram_id=user_id, 
        contest_id=get_default_contest_id()
    )
    state = RegistrationSG.menu
    if user.phone:
        state = GiftSG.join
    if member:
        state = GiftSG.main
        
    await dialog_manager.start(state=state, 
                                mode=StartMode.RESET_STACK, 
                                show_mode=ShowMode.DELETE_AND_SEND,
                                data={})

@router.message(Command("referral"))
async def export(message: Message, dialog_manager: DialogManager, db_container):
    # await dialog_manager.start(state=GiftSG.referal, 
    #                             mode=StartMode.RESET_STACK, 
    #                             show_mode=ShowMode.DELETE_AND_SEND,
    #                             data={})
    pass