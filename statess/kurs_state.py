from aiogram.fsm.state import State, StatesGroup
class KursAnketaState(StatesGroup):
    ism_familiya = State()
    kurs_nomi = State()
    telefon_raqam = State()
    manzili = State()
