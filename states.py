from aiogram.fsm.state import StatesGroup , State

class YangiAriza(StatesGroup):
    name = State()
    age = State()
    phone = State()
    jobs = State()
    goal = State()