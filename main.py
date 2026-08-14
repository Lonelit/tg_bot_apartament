"""
Точка входа в бот-анкету
main.py создает объект бота, создает Dispatcher, подключает роутеры с обработчиками
и запускает pooling (бот сам опрашивает телеграмм сервер и забирает новые
события(команды, нажатия накнопки, воод сообщения))
"""
import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import get_settings
from handlers import get_routers

async def main():
    """
    Создает все основные объекты aiogram и запускает бота
    """
    # 1. загружаем настройки (токин бота)
    settings = get_settings()
    # bot - объект, через который программа отправляет запросы в тг api
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    # Диспетчер получает события от тг (от сервера) и передает их подходящим хендлерам
    dispatcher = Dispatcher()

    # Подключаем все router-объекты
    # get_routers() = (start.router, estimate.router)
    # *get_routers() = start.router, estimate.router
    dispatcher.include_routers(*get_routers())

    # запускаем лонгпулинг long-pooling
    await dispatcher.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())

