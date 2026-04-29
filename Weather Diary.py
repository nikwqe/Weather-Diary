# Weather Diary

## Автор
Aparkina Nika

## Описание
Консольное приложение для записи данных о погоде, фильтрации и построения графиков температуры.

## Как запустить
1. Установите зависимость:
2. Запустите основную программу:
## Возможности
- Добавление, просмотр, удаление записей
- Фильтрация по дате и температуре
- Построение графика температуры
- Сохранение и загрузка данных в JSON

## Пример использования
(подробности в коде или можно добавить скриншоты)
from datetime import datetime

class WeatherEntry:
    def __init__(self, date, temperature, description, precipitation):
        self.date = date
        self.temperature = temperature
        self.description = description
        self.precipitation = precipitation

    def to_dict(self):
        return {
            "date": self.date.strftime("%Y-%m-%d"),
            "temperature": self.temperature,
            "description": self.description,
            "precipitation": self.precipitation
        }

    @staticmethod
    def from_dict(data):
        return WeatherEntry(
            datetime.strptime(data["date"], "%Y-%m-%d"),
            data["temperature"],
            data["description"],
            data["precipitation"]
        )
from datetime import datetime

def validate_date(date_string):
    try:
        return datetime.strptime(date_string, "%Y-%m-%d")
    except ValueError:
        return None

def validate_temperature(temp_string):
    try:
        return float(temp_string)
    except ValueError:
        return None
import json
import matplotlib.pyplot as plt
from models import WeatherEntry

class WeatherDiary:
    def __init__(self):
        self.entries = []

    def add_entry(self, entry):
        self.entries.append(entry)

    def remove_entry(self, date_str):
        self.entries = [e for e in self.entries if e.date.strftime("%Y-%m-%d") != date_str]

    def filter_by_date(self, date_str):
        return [e for e in self.entries if e.date.strftime("%Y-%m-%d") == date_str]

    def filter_by_temperature(self, temp):
        return [e for e in self.entries if e.temperature == temp]

    def save(self, filename):
        with open(filename, "w") as f:
            json.dump([e.to_dict() for e in self.entries], f)

    def load(self, filename):
        try:
            with open(filename) as f:
                data = json.load(f)
                self.entries = [WeatherEntry.from_dict(d) for d in data]
        except Exception:
            self.entries = []

    def plot_temperature(self):
        if not self.entries:
            print("No data to plot.")
            return
        dates = [e.date for e in self.entries]
        temps = [e.temperature for e in self.entries]
        plt.plot(dates, temps, marker='o')
        plt.xlabel("Date")
        plt.ylabel("Temperature")
        plt.title("Temperature by Date")
        plt.grid(True)
        plt.tight_layout()
        plt.show()
import sys
from datetime import datetime
from models import WeatherEntry
from controller import WeatherDiary
from utils import validate_date, validate_temperature

FILENAME = "data.json"

def main():
    diary = WeatherDiary()
    diary.load(FILENAME)

    while True:
        print("\nWeather Diary Menu:")
        print("1. Add Entry")
        print("2. View All Entries")
        print("3. Remove Entry")
        print("4. Filter by Date")
        print("5. Filter by Temperature")
        print("6. Plot Temperature")
        print("7. Save and Exit")

        choice = input("Choose an option (1-7): ")

        if choice == '1':
            add_entry(diary)
        elif choice == '2':
            view_entries(diary)
        elif choice == '3':
            remove_entry(diary)
        elif choice == '4':
            filter_by_date(diary)
        elif choice == '5':
            filter_by_temperature(diary)
        elif choice == '6':
            diary.plot_temperature()
        elif choice == '7':
            diary.save(FILENAME)
            print("Data saved. Exiting.")
            sys.exit()
        else:
            print("Invalid choice. Try again.")

def add_entry(diary):
    date_str = input("Enter date (YYYY-MM-DD): ")
    date_obj = validate_date(date_str)
    if not date_obj:
        print("Invalid date format.")
        return

    temp_str = input("Enter temperature: ")
    temp = validate_temperature(temp_str)
    if temp is None:
        print("Invalid temperature.")
        return

    description = input("Enter description: ")
    precipitation = input("Enter precipitation info: ")

    entry = WeatherEntry(date_obj, temp, description, precipitation)
    diary.add_entry(entry)
    print("Entry added.")

def view_entries(diary):
    if not diary.entries:
        print("No entries.")
        return
    for e in diary.entries:
        print(f"{e.date.strftime('%Y-%m-%d')}: {e.temperature}°C, {e.description}, Precipitation: {e.precipitation}")

def remove_entry(diary):
    date_str = input("Enter date of entry to remove (YYYY-MM-DD): ")
    diary.remove_entry(date_str)
    print("Entry(s) removed if existed.")

def filter_by_date(diary):
    date_str = input("Enter date to filter (YYYY-MM-DD): ")
    filtered = diary.filter_by_date(date_str)
    if not filtered:
        print("No entries found for this date.")
        return
    for e in filtered:
        print(f"{e.date.strftime('%Y-%m-%d')}: {e.temperature}°C, {e.description}, Precipitation: {e.precipitation}")

def filter_by_temperature(diary):
    temp_str = input("Enter temperature to filter: ")
    temp = validate_temperature(temp_str)
    if temp is None:
        print("Invalid temperature.")
        return
    filtered = diary.filter_by_temperature(temp)
    if not filtered:
        print("No entries with this temperature.")
        return
    for e in filtered:
        print(f"{e.date.strftime('%Y-%m-%d')}: {e.temperature}°C, {e.description}, Precipitation: {e.precipitation}")

if __name__ == "__main__":
    main()
