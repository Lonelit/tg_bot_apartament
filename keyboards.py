from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

# Допустимые классы ремонта
REPAIR_CLASSES =("Эконом", "Стандарт", "Премиум",)
def repair_class_keyboard() -> ReplyKeyboardMarkup:
    """
    Создает обычную телеграмм-клавиатуру
    Появляется вместо стандартной клавы ввода текста
    """
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Эконом")],
            [KeyboardButton(text="Стандарт")],
            [KeyboardButton(text="Премиум")]
        ],
        # компактная клавиатура
        resize_keyboard=True,
        # после выбора скрыть клавиатуру
        one_time_keyboard=True,
        input_field_placeholder="Выберите класс ремонта"
    )
# чтобы сделать 2 кнопки в строчке нужно написать
# [KeyboardButton(text="Эконом"), KeyboardButton(text="Стандарт")]