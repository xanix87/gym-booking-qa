import csv
from booking import booking_status

with open("tests/cases.csv", encoding="utf-8") as file:
    rows = csv.reader(file)
    next(rows)  # Пропускаем заголовок таблицы.
    for number, booked, minutes, places, expected in rows:
        result = booking_status(booked == "1", int(minutes), int(places))
        print(number, result)
        assert result == expected, "Ожидалось: " + expected

print("Все проверки пройдены")
