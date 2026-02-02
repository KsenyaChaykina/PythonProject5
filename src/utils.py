import logging
import os
import pathlib

import pandas as pd
from datetime import datetime

import requests
from dotenv import load_dotenv

logger = logging.getLogger("utils")
logger.setLevel(logging.DEBUG)
base_path = pathlib.Path(__file__).parent.parent
file_path = base_path / 'logs/reports.log'
file_handler = logging.FileHandler(file_path, 'w', encoding='utf-8')
file_handler.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s", datefmt="%y-%m-%d %H:%M:%S")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


def get_date_range(date_str: str, range_type: str = 'M'):
    """ Принимает строку даты (YYYY-MM-DD) и диапазон, по умолчанию: от начала месяца до указанной даты """
    end_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    if range_type == 'M':
        start_date = end_date.replace(day=1)
    elif range_type == 'Y':
        start_date = end_date.replace(month=1, day=1)
    elif range_type == 'ALL':
        start_date = datetime.fromtimestamp(0).date()
    elif range_type == 'W':
        week_day = end_date.weekday()
        start_date = end_date.replace(day=end_date.day - week_day)
    else:
        start_date = end_date

    return start_date, end_date


def reading_transactions() -> list[dict]:
    """ Считывает финансовые операции из EXCEL-файла """
    logger.info("Начало работы программы")
    # file_path_excel = base_path / 'data_tests/test_operations.xlsx'
    file_path_excel = base_path / 'data/operations.xlsx'
    rd_transactions = pd.read_excel(file_path_excel)
    rd_transactions_filled = rd_transactions.fillna(0)
    rd_transactions_filled['Сумма операции'] = rd_transactions_filled['Сумма операции'].astype(str).str.replace(',',
                                                                                                                '.').astype(
        float)
    transactions = rd_transactions_filled.to_dict(orient='records')
    logger.info("Данные получены")
    return transactions


def filter_date_transactions(transactions: list[dict], date_range: tuple) -> list[dict]:
    """ Отфильтровывоет транзакции по заданной дате за выбранный период """
    logger.info("Начало работы программы")
    filter_transactions = []
    start_date, end_date = date_range
    for transaction in transactions:
        date_transaction = datetime.strptime(transaction["Дата операции"], '%d.%m.%Y %H:%M:%S').date()
        if start_date <= date_transaction <= end_date:
            filter_transactions.append(transaction)
    logger.info("Данные получены")
    return filter_transactions


def total_user_expenses(filter_transactions: list[dict]) -> float:
    """ Общая сумма расходов """
    logger.info("Начало работы программы")
    transactions_listed = filter_transactions
    total_expenses = sum(
        t['Сумма операции'] for t in transactions_listed if t['Сумма операции'] < 0 and t["Статус"] == "OK")
    logger.info("Данные получены")
    return abs(total_expenses)


def total_user_receipts(filter_transactions: list[dict]) -> float:
    """ Общая сумма поступлений """
    logger.info("Начало работы программы")
    transactions_listed = filter_transactions
    total_receipts = sum(
        t['Сумма операции'] for t in transactions_listed if t['Сумма операции'] > 0 and t["Статус"] == "OK")
    logger.info("Данные получены")
    return total_receipts


def get_currency_rate(base_currency: str = 'USD'):
    """ Возвращает через вызов API курс валюты по отношению к рублю """
    logger.info("Начало работы программы")
    url = f"https://open.er-api.com/v6/latest/{base_currency}"
    load_dotenv()
    api_key = os.getenv('API_KEY')
    headers = {"apikey": api_key}
    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        if response.status_code == 200 and data['result'] == 'success':
            result = data['rates']['RUB']
            logger.info("Данные получены")
            return result
        else:
            return None
    except Exception as e:
        print(f"Ошибка запроса: {e}")
        return None


if __name__ == "__main__":
    print(get_date_range('2019-05-17', 'M'))
