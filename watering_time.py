from datetime import date, timedelta

# Средние значения интервалов из предыдущих наблюдений
MONTHLY_INTERVALS = {
    1: timedelta(29),
    2: timedelta(28),
    3: timedelta(28),
    4: timedelta(26),
    5: timedelta(25),
    6: timedelta(23),
    7: timedelta(22),
    8: timedelta(20),
    9: timedelta(23),
    10: timedelta(20),
    11: timedelta(24),
    12: timedelta(22),
}
# Сообщения
START_MSG = "Итак, ты хочешь узнать, пора ли поливать суккуленты?"
INPUT_DATE_MSG = "Введи последнюю дату полива в формате дд.мм.гггг: "
INPUT_TRANSPLANTATION_MSG = (
    "Была ли пересадка недавно? Введи любой символ, если да. "
    "В ином случае просто нажми Enter."
)

MISSED_WATERING_MSG = "Время поливать! Срочно!!!"
REGULAR_WATERING_MSG = "Да, можно приступать к поливу."
FEEDING_MSG = "Можно добавить подкормку."
NOT_NOW_MSG = "Пока не надо. Следующий полив через {days} дней ({date})."
TRANSPLANTATION_MSG = "Пора задуматься о сезонной пересадке."


def get_watering_date():
    """Принимает информацию о последнем поливе и выдает бесценные советы."""
    print(START_MSG)
    prev_watering_info = input(INPUT_DATE_MSG)
    transplantation_status = input(INPUT_TRANSPLANTATION_MSG)

    day, month, year = map(int, prev_watering_info.split('.'))
    prev_date = date(year, month, day)
    curr_date = date.today()
    curr_month = curr_date.month
    curr_interval = curr_date - prev_date

    if curr_interval > max(MONTHLY_INTERVALS.values()):
        print(MISSED_WATERING_MSG)
    elif curr_interval >= MONTHLY_INTERVALS[month]:
        print(REGULAR_WATERING_MSG)
        if curr_month == 3:
            print(FEEDING_MSG)
    else:
        next_watering_date = prev_date + MONTHLY_INTERVALS[month]
        print(
            NOT_NOW_MSG.format(
                days=(next_watering_date - curr_date).days,
                date=next_watering_date.strftime('%d.%m.%Y'),
            )
        )

    if not transplantation_status and (
        curr_month in range(3, 6) or curr_month in range(9, 12)
    ):
        print(TRANSPLANTATION_MSG)


if __name__ == "__main__":
    get_watering_date()
