import json
from datetime import datetime

from src.utils import (filter_date_transactions, get_currency_rate, get_date_range, reading_transactions,
                       total_user_expenses, total_user_receipts)


def main_view():
    print("Введите дату в формате 'YYYY-MM-DD':")

    while True:
        """ВВод даты"""
        user_date = input()
        try:
            valid_date = datetime.strptime(user_date, "%Y-%m-%d")
            print(f"Дата принята: {valid_date.date()}")
            break
        except ValueError:
            print("Неверный формат. Пожалуйста, используйте YYYY-MM-DD.")

    print("Введите период формирования отчета: W, M, Y или ALL.")

    while True:
        """Выбор периода"""
        user_range = input()
        upper_user_range = user_range.upper()
        if upper_user_range == "W":
            print("Вы выбрали W — неделя, на которую приходится дата.")
            break
        elif upper_user_range == "M" or " ":
            print("Вы выбрали M — месяц, на который приходится дата.")
            break
        elif upper_user_range == "Y":
            print("Вы выбрали Y — год, на который приходится дата.")
            break
        elif upper_user_range == "ALL":
            print("Вы выбрали ALL — все данные до указанной даты.")
            break
        else:
            print(f"Период {upper_user_range} недоступен. Выберете другой период.")

    print("Формируем отчет за выбранные период")

    date_range = get_date_range(user_date, user_range)
    transactions = reading_transactions()
    filtered_transactions = filter_date_transactions(transactions, date_range)
    print(json.dumps(filtered_transactions, ensure_ascii=False, indent=4))

    print("Вывести общую сумму расходов за выбранный период?")

    while True:
        """Общая сумма расходов"""
        user_expenses = input()
        upper_user_expenses = user_expenses.upper()
        if upper_user_expenses == "ДА":
            total_expenses = total_user_expenses(filtered_transactions)
            print(f"Общая сумма расходов: {total_expenses}")
            break
        if upper_user_expenses == "НЕТ" or " ":
            break

    print("Вывести общую сумму поступлений за выбранный период?")

    while True:
        """Общая сумма поступлений"""
        user_receipts = input()
        upper_user_receipts = user_receipts.upper()
        if upper_user_receipts == "ДА":
            total_receipts = total_user_receipts(filtered_transactions)
            print(f"Общая сумма поступлений: {total_receipts}")
            break
        if upper_user_receipts == "НЕТ" or " ":
            break

    print("Вывести курс валют на текущий момент?")

    while True:
        user_currency_rate = input()
        upper_currency_rate = user_currency_rate.upper()
        if upper_currency_rate == "ДА":
            print("Введите аббревиатуру валюты:")
            user_input_1 = input()
            total_receipts = get_currency_rate(user_input_1)
            print(f"Курс валюты {user_input_1}: {total_receipts}")
        if upper_currency_rate == "НЕТ" or " ":
            break

    return ""


if __name__ == "__main__":
    print(main_view())
