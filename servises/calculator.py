from dataclasses import dataclass

@dataclass
class RepairRates:
    # стоимость работ по стенам за 1 кв.м
    wall_labor: int

    # стоимость материалов для стен
    wall_materials: int

    # стоимость работ по полу
    floor_labor: int

    # стоимость материалов для пола
    floor_materials: int

    # стоимость работ по потолку
    ceiling_labor: int

    # стоимость материалов для потолка
    ceiling_materials: int

RATES_BY_CLASS = {
    "Эконом": RepairRates(
        wall_labor=430,
        wall_materials=260,
        floor_labor=520,
        floor_materials=900,
        ceiling_labor=300,
        ceiling_materials=160

    ),
    "Стандарт": RepairRates(
        wall_labor=530,
        wall_materials=360,
        floor_labor=620,
        floor_materials=1000,
        ceiling_labor=400,
        ceiling_materials=260

    ),
    "Премиум": RepairRates(
        wall_labor=630,
        wall_materials=460,
        floor_labor=720,
        floor_materials=1100,
        ceiling_labor=500,
        ceiling_materials=360
    ),
}

def calculate_estimate(
        area,
        ceiling_height,
        rooms,
        repair_class
):
    # получаем расценки для класса ремонта
    rates = RATES_BY_CLASS[repair_class]
    # площадь стен
    wall_area = area * ceiling_height * 1.8

    # считаем, что площадь пола и потолка примерно равна площади квартиры
    floor_area = area
    ceiling_area = area

    # сумма по стенам = площадь стен * (работа+материалы)
    wall_total = wall_area * (rates.wall_labor + rates.wall_materials)

    # сумма по полу = площадь пола * (работа+материалы)
    floor_total = floor_area * (rates.floor_labor + rates.floor_materials)

    # сумма по потолку = площадь потолка * (работа+материалы)
    ceiling_total = ceiling_area * (rates.ceiling_labor + rates.ceiling_materials)

    # за каждую комнату после первой добавляем 5%
    room_complexity = 1 + max(0, rooms-1) * 0.05

    # доставка и уборка
    delivery_and_cleanup = area * 180

    # предварительная сумма
    subtotal = wall_total + floor_total + ceiling_total + delivery_and_cleanup

    # итоговая сумма
    total = subtotal * room_complexity

    return {
        "wall_area": wall_area,
        "floor_area": floor_area,
        "ceiling_area": ceiling_area,
        "wall_total": wall_total,
        "floor_total": floor_total,
        "ceiling_total": ceiling_total,
        "delivery_and_cleanup": delivery_and_cleanup,
        "room_complexity": room_complexity,
        "total": total
    }
def format_money(value):
    return f"{value:,.0f}".replace(","," ") + " руб."

def format_estimate(
        *,
        area,
        ceiling_height,
        rooms,
        repair_class,
        estimate
):
    """ Собираем HTML сметы для отправки пользователю"""
    complexity_percent = round((estimate['room_complexity'] - 1) * 100)
    return (
        "<b>Расчет косметического ремонта</b>\n\n"
        "<b>Исходные данные</b>\n"
        f"Площадь квартиры: <b>{area:g} кв.м</b>\n"
        f"Высота потолков: <b>{ceiling_height:g} м</b>\n"
        f"Количество комнат: <b>{rooms} шт.</b>\n"
        f"Класс ремонта: <b>{repair_class}</b>\n"
        "<b>Расчтные площади: </b>\n"
        f"Стены (примерно): <b>{estimate['wall_area']:.1f} кв.м</b>\n"
        f"Пол: <b>{estimate['floor_area']:.1f} кв.м</b>\n"
        f"Потолок: <b>{estimate['ceiling_area']:.1f} кв.м</b>\n"
        "<b>Смета: </b>\n"
        f"Стены: {format_money(estimate['wall_total'])}\n"
        f"Пол: {format_money(estimate['floor_total'])}\n"
        f"Потолок: {format_money(estimate['ceiling_total'])}\n"
        f"Доставка и уборка: {format_money(estimate['delivery_and_cleanup'])}\n"
        f"Коэф. комнат: +{complexity_percent}%\n"
        f"<b>Итого: +{format_money(estimate['total'])}</b>\n\n"
        "Да, дорого. За то красиво. хотите жить как нищеброды, то нехер считать!\n"
        "Чтобы посчитать заново, нажмите /start"
    )





















