import pathlib
import re
from typing import List

import pandas as pd

from src.utils import reading_transactions
import logging

logger = logging.getLogger("utils")
logger.setLevel(logging.DEBUG)
base_path = pathlib.Path(__file__).parent.parent
file_path = base_path / 'logs/reports.log'
file_handler = logging.FileHandler(file_path, 'w', encoding='utf-8')
file_handler.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s", datefmt="%y-%m-%d %H:%M:%S")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


def get_transactions_by_name(transactions_listed: List[dict]) -> List[dict]:
    """ Фильтрует транзакции. Категория — переводы, в описании есть имя и первая буква фамилии с точкой """
    logger.info("Начало работы программы")
    try:
        transactions = pd.DataFrame(transactions_listed)
        pattern = re.compile(r'\b[А-ЯЁ][а-яё]+\s[А-ЯЁ]\.', re.UNICODE)
        filtered_tr = transactions[transactions["Категория"] == "Переводы"]
        matched_transactions = filtered_tr[filtered_tr["Описание"].str.contains(pattern, regex=True, na=False)]
        logger.info("Данные получены")
        return matched_transactions.to_json(orient="records", force_ascii=False, indent=4)

    except Exception:
        logger.warning("Нет транзакций с категорией 'Переводы'")
        return None


if __name__ == "__main__":
    print(get_transactions_by_name(reading_transactions()))
