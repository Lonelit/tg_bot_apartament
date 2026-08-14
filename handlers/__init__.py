"""
Сбор всех роутеров бота-анкеты
В каждом файле папки handlers создается свой Router
Здесь мы импортируем эти файлы  и возвращаем роутеры одной функцией,
чтобы в main.py можно было подключить их одной строкой
"""

from aiogram import Router
from . import estimate, start
# . обозначает что делаем импорт из текущей директории, то есть handlers

def get_routers():
    return (start.router, estimate.router)


