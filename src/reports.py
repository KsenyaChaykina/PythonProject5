import logging
import pathlib
from datetime import datetime
from typing import Optional

import pandas as pd
from dateutil.relativedelta import relativedelta

from src.utils import reading_transactions

logger = logging.getLogger("utils")
logger.setLevel(logging.DEBUG)
base_path = pathlib.Path(__file__).parent.parent
file_path = base_path / "logs/reports.log"
file_handler = logging.FileHandler(file_path, "w", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s", datefmt="%y-%m-%d %H:%M:%S")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


def spending_by_category(transactions: pd.DataFrame, category: str, date: Optional[str] = None) -> str:
    """Функция возвращает траты по заданной категории за последние три месяца (от переданной даты)"""
    logger.info("Начало работы программы")

    transactions_df = pd.DataFrame(transactions)
    filtered_df = transactions_df[transactions_df["Категория"] == category]
    filtered_by_category = filtered_df.to_dict(orient="records")

    end_date = datetime.strptime(date, "%Y-%m-%d").date()
    if date is None:
        end_date = datetime.now()

    start_date = end_date - relativedelta(months=3)

    filter_transactions = []
    for transaction in filtered_by_category:
        date_transaction = datetime.strptime(transaction["Дата операции"], "%d.%m.%Y %H:%M:%S").date()
        if start_date <= date_transaction <= end_date:
            filter_transactions.append(transaction)

    total_spendings = sum(
        t["Сумма операции"] for t in filter_transactions if t["Сумма операции"] < 0 and t["Статус"] == "OK"
    )
    logger.info("Данные получены")
    return abs(total_spendings)


if __name__ == "__main__":
    print(spending_by_category(reading_transactions(), "Аптеки", "2019-09-09"))
