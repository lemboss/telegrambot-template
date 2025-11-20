from aiogram.fsm.state import State, StatesGroup


class GiftSG(StatesGroup):
    join = State()
    main = State()
    subscriptions = State()
    tg_sub_menu = State()
    vk_sub_menu = State()
    ok_sub_menu = State()
    rutube_sub_menu = State()
    rutube_complete = State()
    referal = State()