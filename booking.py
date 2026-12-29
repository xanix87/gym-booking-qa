def booking_status(already_booked, minutes_left, places):
    if already_booked:
        return "Уже записан"
    if minutes_left <= 0:
        return "Запись закрыта"
    if places <= 0:
        return "Лист ожидания"
    return "Запись подтверждена"


if __name__ == "__main__":
    # До занятия 15 минут, осталось одно место.
    print(booking_status(False, 15, 1))
