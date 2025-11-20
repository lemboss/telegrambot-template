from aiogram.fsm.state import State, StatesGroup


class RegistrationSG(StatesGroup):
    menu = State()
    get_name = State()
    confirm_name = State()
    get_tel = State()
    bad_tel = State()
    confirm_tel = State()
    agreement = State()
