from aiogram.enums import ContentType
from aiogram_dialog import DialogManager
from aiogram_dialog.api.entities.media import MediaAttachment
from config import settings

async def getter_contest_media(dialog_manager: DialogManager, **_):
    return {
        "contest_pic": MediaAttachment(type=ContentType.PHOTO, path="bot/assets/Banner_TARAn_1.png"),
    }
    

async def show_polycy(dialog_manager: DialogManager, **kwargs):
    return {
        "show_polycy": dialog_manager.dialog_data.get("polycy", False),
        "polycy_document": MediaAttachment(type=ContentType.DOCUMENT, path="bot/assets/polycy.docx", filename="Политика_конфиденциальности.docx")
    }
    
async def getter_input_date(dialog_manager: DialogManager, **_):
    dd = dialog_manager.dialog_data
    return {
        "name_client": dd.get("name_client", "ИМЯ"),
        "tel_client": dd.get("tel_client", "+79998887766")
    }