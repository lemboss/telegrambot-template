from aiogram.enums import ContentType
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.text import Const, Format
from aiogram_dialog.widgets.kbd import Button, Next, LoginURLButton, RequestContact
from aiogram_dialog.widgets.markup.reply_keyboard import ReplyKeyboardFactory
from aiogram_dialog.widgets.input import TextInput, MessageInput
from aiogram_dialog.widgets.media import DynamicMedia
from .states import RegistrationSG
from .getters import getter_input_date, show_polycy, getter_contest_media
from .handlers import (get_name__set_input_handler, is_tel, get_tel__set_input_handler, get_tel__contact_handler,
                       get_tel__incorrect_input_handler, agreement__send_polycy_handler, agreement__accept_conditions_handler)

input_tel_widget = TextInput(
    id="input_tel1",
    type_factory=is_tel,
    on_error=None,
    on_success=get_tel__set_input_handler
)

register_dialog = Dialog(
    Window(
        DynamicMedia("contest_pic"),
        Const("""
☄️ <b><u>Конкурс от Юридической Группы Таран</u></b>

🎁 <b><u>Главные призы</u></b>:
- Лада Калина
- 150 000 рублей
- IPhone 15

🥇<b><u>Как проходит?</u></b>
<i>Конкурс состоит из двух этапов:</i>
1. 28 декабря: 
Подведение первых итогов. Мы разыграем: <b><u>iPhone 15, 150 000 рублей, 200 фишек (номерков)</u></b>. Только те, кто получит эти фишки, станут финалистами и будут бороться за Ладу Калину.
2. 1 февраля: Финальный розыгрыш. Из 200 финалистов будет выбран победитель, который получит <b><u>Ладу Калину</u></b>. 

🪪 <b><u>Как участвовать и победить?</u></b>
<i>Нужно выполнить простые действия:</i>
- Подписаться на наши ресурсы: **ВКонтакте, Одноклассники, Телеграм-канал и RuTube.
- Приглашать друзей.

<blockquote><b><u>⚠️ Каждое выполненное действие увеличивает ваш шанс выиграть!</u></b></blockquote>
"""),
        Button(
            Const("Начать регистрацию"),
            id="to_start_register_btn",
            on_click=Next(
                id="to_input_name_registration"
            ),
        ),
        state=RegistrationSG.menu,
        getter=getter_contest_media
    ),
    Window(
        Const("📝 <b>Пожалуйста, напишите ваше ИМЯ:</b>"),
        Const(""),
        Const("🔒 <i>Ваши данные будут использованы только для связи и не будут переданы третьим лицам.</i>⚠️"),
        TextInput(
            id="input_name",
            on_success=get_name__set_input_handler
        ),
        state=RegistrationSG.get_name,
    ),
    Window(
        Const("📱 <b>Проверьте, правильно ли указано имя:</b>"),
        Const(""),
        Format("Имя: <code>{name_client}</code>"),
        Const("Если всё верно, нажмите кнопку ниже.\nЕсли требуется изменить имя, просто напишите его заново."),
        Button(
            Const("✅ Подтвердить"),
            id="to_complete_name_btn",
            on_click=Next(
                id="to_input_number_registration"
            ),
        ),
        TextInput(
            id="input_name2",
            on_success=get_name__set_input_handler
        ),
        state=RegistrationSG.confirm_name,
        getter=getter_input_date
    ),
    Window(
        Const("💡 <b>Пожалуйста, укажите ваш номер телефона:</b>"),
        Const(""),
        Const('Введите номер телефона или воспользуйтесь кнопкой "Поделитесь контактом"'),
        Const(""),
        Const("🔒 <i>Ваш номер будет использован исключительно для связи.</i>⚠️"),
        RequestContact(
            Const("📲 Поделиться контактом")  
        ),
        MessageInput(
            func=get_tel__contact_handler,
            id="input_contact",
            content_types=ContentType.CONTACT
        ),
        TextInput(
            id="input_tel1",
            type_factory=is_tel,
            on_error=get_tel__incorrect_input_handler,
            on_success=get_tel__set_input_handler
        ),
        markup_factory=ReplyKeyboardFactory(
            one_time_keyboard=True,
            input_field_placeholder=Const("В формате 89998887766"),
            resize_keyboard=True,
        ),
        state=RegistrationSG.get_tel
    ),
    Window(
        Const("⛔ <b>Неверный формат телефона. Пожалуйста, введите ваш телефон:</b>"),
        Const(""),
        Const("<blockquote>Примеры номера:\n79998887766 / +79998887766 / 89998887766</blockquote>"),
        RequestContact(
            Const("📲 Поделиться контактом")  
        ),
        MessageInput(
            func=get_tel__contact_handler,
            id="input_contact",
            content_types=ContentType.CONTACT
        ),
        TextInput(
            id="input_tel1",
            type_factory=is_tel,
            on_error=get_tel__incorrect_input_handler,
            on_success=get_tel__set_input_handler
        ),
        markup_factory=ReplyKeyboardFactory(
            one_time_keyboard=True,
            input_field_placeholder=Const("В формате 89998887766"),
            resize_keyboard=True,
        ),
        state=RegistrationSG.bad_tel,
    ),
    Window(
        Const("📱 <b>Проверьте, правильно ли указано номер:</b>"),
        Const(""),
        Format("Имя: <code>{tel_client}</code>"),
        Const("Если всё верно, нажмите кнопку ниже.\nЕсли требуется изменить телефон, просто напишите его заново."),
        Button(
            Const("✅ Подтвердить"),
            id="to_complete_tel_btn",
            on_click=Next(id="to_polycy_registration"),
        ),
        TextInput(
            id="input_tel1",
            type_factory=is_tel,
            on_success=get_tel__set_input_handler
        ),
        state=RegistrationSG.confirm_tel,
        getter=getter_input_date
    ),
    Window(
        Const("Нажимая на кнопку ниже вы подтверждаете свое согласие на получение информации, согласие на обработку персональных данных в соответствии с нашей Политикой конфиденциальности"),
        Button(
            Const("✅ Я согласен"),
            id="to_accept_agreement_btn",
            on_click=agreement__accept_conditions_handler,
        ),
        Button(
            Const("📄 Политика конфиденциальности"),
            id="to_show_polycy_btn",
            on_click=agreement__send_polycy_handler,
        ),
        DynamicMedia("polycy_document", when="show_polycy"),
        state=RegistrationSG.agreement,
        getter=show_polycy
    ),
    
    # в бд улетят chat_id, name, tel, created_at
    # в другую таблицу улетит конкурс и при клике на кнопку участвовать улетит конкурс/участник/его номер
)
