from aiogram.fsm.state import State, StatesGroup

class EstimateForm(StatesGroup):
    """

    """
    # ввод площади квартиры
    area = State()

    # ввод высоты потолка
    ceiling_height = State()

    # ввод количества комнат
    rooms = State()

    #выбор класса ремонта с клавиатуры
    repair_class = State()
