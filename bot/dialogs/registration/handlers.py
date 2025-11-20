import logging
import re
from datetime import datetime
from aiogram import Bot
from aiogram.types import CallbackQuery, Message, FSInputFile
from aiogram_dialog import DialogManager, StartMode, ShowMode
from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog import ShowMode
from .states import RegistrationSG
from ..gift.states import GiftSG
from bot.utils.exceptions import InvalidPhoneNumberError

logger = logging.getLogger(__name__)
    
async def get_name__set_input_handler(_: CallbackQuery, __: Button, dialog_manager: DialogManager, input_name: str):
    dd = dialog_manager.dialog_data
    dd["name_client"] = input_name
    if dialog_manager.current_context().state == RegistrationSG.get_name:
        await dialog_manager.next()
    
    
def is_tel(input_tel: str):
    pattern = re.compile(
        r'^(?:\+7|8|7)[\s-]?'
        r'(?:\(\d{3}\)|\d{3})[\s-]?'
        r'\d{3}[\s-]?\d{2}[\s-]?\d{2}$'
    )
    if pattern.fullmatch(input_tel):
        return input_tel
    raise InvalidPhoneNumberError(input_tel)

async def get_tel__incorrect_input_handler(_: CallbackQuery, __: Button, dialog_manager: DialogManager, error: InvalidPhoneNumberError):
    await dialog_manager.switch_to(RegistrationSG.bad_tel)

async def get_tel__set_input_handler(_: CallbackQuery, __: Button, dialog_manager: DialogManager, input_tel: str):
    dd = dialog_manager.dialog_data
    dd["tel_client"] = input_tel
    await dialog_manager.switch_to(RegistrationSG.confirm_tel)
    
async def get_tel__contact_handler(
        message: Message,
        widget: MessageInput,
        dialog_manager: DialogManager) -> None:
    tel = message.contact.phone_number
    try:
        correct_tel = is_tel(tel)
        await get_tel__set_input_handler(None, None, dialog_manager, correct_tel)
    except InvalidPhoneNumberError:
        await get_tel__incorrect_input_handler(None, None, dialog_manager, InvalidPhoneNumberError())
        
async def agreement__send_polycy_handler(
        callback: CallbackQuery,
        widget: Button,
        dialog_manager: DialogManager) -> None:
    dialog_manager.dialog_data["polycy"] = True
    
async def agreement__accept_conditions_handler(
        callback: CallbackQuery,
        widget: Button,
        dialog_manager: DialogManager) -> None:

    db_container = dialog_manager.middleware_data.get("db_container")
    session = dialog_manager.middleware_data.get("session")
    name = dialog_manager.dialog_data.get("name_client")
    tel = dialog_manager.dialog_data.get("tel_client")
    
    await db_container.user_service.end_register_system(callback.from_user.id, name, tel, datetime.now())
    await session.commit()
    await dialog_manager.start(state=GiftSG.join, mode=StartMode.RESET_STACK)
    logger.info(f"Прошел регистрацию user. id={callback.from_user.id}")