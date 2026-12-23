def booking_status(already_booked: bool, minutes_left: int, places: int) -> str:
    """Вернуть решение о записи посетителя на одно занятие."""
    if already_booked:
        return "Уже записан"
    if minutes_left <= 0:
        return "Запись закрыта"
    if places <= 0:
        return "Лист ожидания"
    return "Запись подтверждена"
