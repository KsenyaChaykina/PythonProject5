import json
import unittest

from src.services import get_transactions_by_name


class TestFilterTransfers(unittest.TestCase):
    def test_get_transactions_by_name(self):
        expected_data = [
            {"Номер карты": 1, "Категория": "Переводы", "Описание": "Иван П."},
            {"Номер карты": 5, "Категория": "Переводы", "Описание": "Елена С."},
        ]

        expected_data_2 = [
            {"Номер карты": 1, "Категория": "Аптеки", "Описание": "Иван П."},
            {"Номер карты": 5, "Категория": "Ж/д билеты", "Описание": "Елена С."},
        ]

        result_json = get_transactions_by_name(expected_data)
        result_data = json.loads(result_json)

        self.assertEqual(result_data, expected_data)
        self.assertEqual(len(result_data), 2)

        result_json_2 = get_transactions_by_name(expected_data_2)
        result_data_2 = json.loads(result_json_2)
        self.assertEqual(len(result_data_2), 0)


if __name__ == "__main__":
    unittest.main()
