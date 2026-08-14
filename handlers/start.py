"""
команды для бота-анкеты
/start начинает заполнение анкеты

/cansel отменяет активный диалог
"""
from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove, ReplyKeyboardMarkup

from states import EstimateForm

router = Router(name=__name__)

@router.message(CommandStart())
async def command_start(message:Message, state:FSMContext):
    """
    Запускаем анкету по команде /start
    * перед этим мы очищаем старые данные fsm
    """
    await state.clear()
    # Запускаем первый шаг формы
    await state.set_state(EstimateForm.area)
    await message.answer(
        "Здравствуйте! Расчитаем стоимость косметического ремонта.\n\n"
        "Введите площадь квартиры в кв.метрах (например 45.5):",
        reply_markup=ReplyKeyboardRemove()
    )

@router.message(Command("cansel"))
async def command_cansel(message:Message, state: FSMContext):
    """ Отменяет текущий расчет по команде /cansel """
    # Получаем текущее состояние пользователя
    # Если состояния нет, значит пользователь не заполнял данные для расчета
    current_state = await state.get_state()
    if current_state is None:
        await message.answer("Сейчас нет активного расчета! нажмите /start чтобы начать")
        return
    # если состояние есть, то if не выполнится. тогда очищаем его вместе с данными расчета
    await state.clear()
    await message.answer(
        "Расчет отменен! нажмите /start чтобы начать заново",
        reply_markup=ReplyKeyboardRemove()
    )

@router.message(Command("help"))
async def command_help(message: Message):

    help_text = (
        "🤖 **Справка по боту калькулятора ремонта**\n\n"
        "Этот бот поможет вам быстро рассчитать предварительную стоимость ремонта.\n\n"
        "📌 **Доступные команды:**\n"
        "/start — Начать расчет заново (сбросит текущий прогресс)\n"
        "/cansel — Отменить текущий расчет и очистить данные\n"
        "/help — Показать это справочное сообщение\n\n"
        "⚙️ **Как проходит расчет:**\n"
        "1. Вы вводите площадь планируемого ремонта, например 25.5.\n"
        "2. Вводите высоту потолков, например 2,8.\n"
        "3. Добавляете количество комнат, например 3.\n"
        "4. Выбираете вид ремонта из списка.\n"
        "5. Получаете подробный построчный чек!"
    )
    # Используем parse_mode="Markdown", чтобы текст с астерисками (**) стал жирным
    await message.answer(help_text, parse_mode="Markdown")