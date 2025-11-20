from aiogram.types import ContentType
from aiogram import F
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.media import DynamicMedia
from aiogram_dialog.widgets.text import Const, Format
from aiogram_dialog.widgets.kbd import Button, Next, SwitchTo, Url, WebApp
from aiogram_dialog.widgets.input import TextInput, MessageInput
from .states import GiftSG
from .getters import getter_contest_media, getter_referal, getter_ticket, getter_subs, getter_sub_pages
from .handlers import (join__handler, suscription__check_tg_chnl_handler, main__check_updates_handler,
                       suscription__tmp_ok_handler, suscription__tmp_rutube_handler, suscription__tmp_vk_handler,
                       suscription__rutube_handler)

gift_dialog = Dialog(
    Window(
        DynamicMedia("contest_pic"),
        Const("⚡️ <b>ТАРАН ДАРИТ АВТО + IPHONE + КРУГЛУЮ СУММУ</b> ⚡️"),
        Const(" "),
        Const("🔥 Подпишись на группы и выиграй:"),
        Const(" "),
        Const("- 🚗  LADA Kalina"),
        Const("- ✨ Айфон 15 модели"),
        Const("- 💰 ₽150 000 наличными"),
        Const(" "),
        Const("🤑 Шанс твоей мечты всего в одном клике!"),
        Const(" "),
        Const("Скорее присоединяйся и побеждай вместе с Таран Маргаритой Олеговной!"),
        Button(
            Const("Участвовать"),
            id="to_join_gift_btn",
            on_click=join__handler,
        ),
        state=GiftSG.join,
        getter=getter_contest_media,
    ),
    Window(
        DynamicMedia("main_pic"),
        Const("❗️ <b>Вы участвуете в розыгрыше</b> ❗️"),
        Const(" "),
        Const("<blockquote><b>Как увеличить шанс на победу?!</b></blockquote> "),
        Const("🎯 <b>Выполняй задания — больше шансов!</b>"),
        Const("  • <u>Каждая подписка на наш ресурс — это дополнительный шанс на победу</u>"),
        Const("👥 <b>Приглашайте друзей!</b>"),
        Const("  • <u>Каждый приглашённый друг увеличивает ваши шансы</u>"),    
        Format("🎟 Ваш порядковый номер: {ticket}"),
        Const(" "),
        Const("<blockquote>👀 Следите за новостями и обращайтесь в техподдержку при возникновении вопросов</blockquote>"),
        Button(
            Const("🕹 Выполняй задания 🕹"),
            id="to_subscription_list_btn",
            on_click=main__check_updates_handler,
        ),
        SwitchTo(
            Const("Пригласить друзей"),
            id="to_invite_frind_btn",
            state=GiftSG.referal
        ),
        Url(
            Const("🛠 Тех. поддержка"),
            url=Const("https://t.me/taran_law_groupp")
        ),
        state=GiftSG.main,
        getter=getter_ticket
    ),
    Window(
        DynamicMedia("qr_code_pic"),
        Const("👥 <b>Реферальная программа</b>"),
        Const(" "),
        Const("<blockquote>Приглашай друзей, увеличивай шансы на победу!</blockquote>"),
        Const(" "),
        Format("💎 Приглашено [<b><ins>{count_refs}</ins></b>] пользователей"),
        Const(" "),
        Const("💫 Увеличьте свои шансы на победу! 💫"),
        Const("     — Отправьте ссылку друзьям\n     — Покажите QR-код"),
        Const(" "),
        Const("🔗 Ваша реферальная ссылка ниже 👇"),
        Format("<code>https://t.me/{bot}?start={user_id}</code>"),
        Const(" "),
        # Const("👀 Для получения дополнительной информации об условиях реферальной программы нажмите на кнопку «Условия»."),
        SwitchTo(
            Const("В главное меню"),
            id="to_main_menu_btn",
            state=GiftSG.main,
        ),
        state=GiftSG.referal,
        getter=getter_referal,
    ),
    Window(
        Format("<u><b>ЗАДАНИЕ №1</b></u>"),
        Const(" "),
        Const("<blockquote>⚠️ Подпишитесь на наше сообщество в <b>Телеграм</b> ⚠️</blockquote>"),
        Url(
            Const("📢 Подписаться"), 
            url=Format("{tg}"),
            id="sub_tg_chnl_btn",
        ),
        Button(
            Const("✅ Проверить подписку"),
            id="check_tg_subs_btn",
            on_click=suscription__check_tg_chnl_handler,
        ),
        SwitchTo(
            Const("🔥 К следующему заданию"),
            id="to_next_subs_btn",
            state=GiftSG.vk_sub_menu
        ),
        state=GiftSG.tg_sub_menu,
        getter=getter_sub_pages
    ),
    Window(
        Format("<u><b>ЗАДАНИЕ №2</b></u>"),
        Const(" "),
        Const("<blockquote>⚠️ Подпишитесь на наше сообщество в <b>ВК</b> ⚠️</blockquote>"),
        Url(
            Const("📢 Подписаться"), 
            url=Format("{vk}"),
            id="sub_vk_chnl_btn"
        ),
        Button(
            Const("✅ Проверить подписку"),
            id="check_vk_subs_btn",
            on_click=suscription__tmp_vk_handler
        ),
        SwitchTo(
            Const("🔥 К следующему заданию"),
            id="to_next_subs_btn",
            state=GiftSG.ok_sub_menu
        ),
        state=GiftSG.vk_sub_menu,
        getter=getter_sub_pages
    ),
    Window(
        Format("<u><b>ЗАДАНИЕ №3</b></u>"),
        Const(" "),
        Const("<blockquote>⚠️ Подпишитесь на наше сообщество в <b>Одноклассниках</b> ⚠️</blockquote>"),
        Url(
            Const("📢 Подписаться"), 
            url=Format("{ok}"),
            id="sub_ok_chnl_btn",
        ),
        Button(
            Const("✅ Проверить подписку"),
            id="check_ok_subs_btn",
            on_click=suscription__tmp_ok_handler
        ),
        SwitchTo(
            Const("🔥 К следующему заданию"),
            id="to_next_subs_btn",
            state=GiftSG.rutube_sub_menu
        ),
        state=GiftSG.ok_sub_menu,
        getter=getter_sub_pages
    ),
    Window(
        Format("<u><b>ЗАДАНИЕ №4</b></u>"),
        Const(" "),
        Const("<blockquote>1. Подпишитесь на наше сообщество в <b>Rutube</b></blockquote>"),
        Const("<blockquote>2. Поставьте лайк на любое видео</blockquote>"),
        Const("<blockquote>3. Напишите комментарий под любым видео</blockquote>"),
        Const(" "),
        Const("<b><i>Обязательно сделайте скриншоты, подтверждающие выполнение заданий</i></b>"),
        Url(
            Const("📢 Перейти на Rutube"), 
            url=Format("{rutube}"),
            id="sub_rutube_chnl_btn",
        ),
        SwitchTo(
            Const("✅ Подтвердить выполнение"),
            id="check_vk_subs_btn",
            state=GiftSG.rutube_complete,
        ),
        SwitchTo(
            Const("🔥 К следующему заданию"),
            id="to_next_subs_btn",
            state=GiftSG.referal
        ),
        state=GiftSG.rutube_sub_menu,
        getter=getter_sub_pages
    ),
    Window(
        Format("<u><b>ЗАДАНИЕ №4</b></u>"),
        Const(" "),
        Const("<blockquote> Отправьте <b>3 скриншота</b>, подтверждающие\n⚠️ подписку\n⚠️ лайк\n⚠️ комментарий</blockquote>"),
        MessageInput(
            suscription__rutube_handler,
            content_types=[ContentType.PHOTO],
            filter=F.media_group_id
        ),
        SwitchTo(
            Const("🔥 Назад"),
            id="to_back_subs_btn",
            state=GiftSG.referal
        ),
        state=GiftSG.rutube_complete,
        getter=getter_sub_pages
    )
)
