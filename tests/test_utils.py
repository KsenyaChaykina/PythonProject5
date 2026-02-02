import datetime
import unittest
from unittest.mock import patch, Mock
import pandas as pd

from src.utils import get_date_range, reading_transactions, filter_date_transactions, total_user_expenses, \
    total_user_receipts, get_currency_rate


class TestGetDateRange(unittest.TestCase):
    """ Тест для даты """

    def test_middle_of_month(self):
        """Тест для недели, на которую приходится дата """
        result = get_date_range("2020-10-15", "W")
        self.assertEqual(result, (datetime.date(2020, 10, 12), datetime.date(2020, 10, 15)))

    def test_beginning_of_month(self):
        """Тест для месяца, на который приходится дата """
        result = get_date_range("2019-01-17", "M")
        self.assertEqual(result, (datetime.date(2019, 1, 1), datetime.date(2019, 1, 17)))

    def test_end_of_year(self):
        """Тест года, на который приходится дата """
        result = get_date_range("2019-05-20", "Y")
        self.assertEqual(result, (datetime.date(2019, 1, 1), datetime.date(2019, 5, 20)))


class TestReadingTransactions(unittest.TestCase):
    """ Тест прочтения файла excel"""

    def test_reading_transactions(self):
        data = {
            'Сумма операции': ["1,000", "2,000"],
            'Другая колонка': ['значение1', 'значение2']
        }
        df = pd.DataFrame(data)
        with patch('pandas.read_excel', return_value=df):
            result = reading_transactions()
            assert "Сумма операции" in result[0]
            assert isinstance(result, list)


class TestFilterDateTransactions(unittest.TestCase):
    """ Тест фильтр транзакций по заданной дате за выбранный период """

    def test_filter_date_transactions(self):
        date = [{'Дата операции': '09.09.2019 14:58:35', 'Статус': 'FAILED', 'Сумма операции': -100000.0},
                {'Дата операции': '09.10.2019 14:58:36', 'Статус': 'FAILED', 'Сумма операции': -600.0},
                {'Дата операции': '09.11.2019 14:58:37', 'Статус': 'OK', 'Сумма операции': -564.0},
                {'Дата операции': '09.12.2019 14:58:38', 'Статус': 'OK', 'Сумма операции': -800.0},
                {'Дата операции': '09.01.2020 14:58:39', 'Статус': 'OK', 'Сумма операции': -100000.0},
                {'Дата операции': '09.02.2020 14:58:40', 'Статус': 'FAILED', 'Сумма операции': 600.0},
                {'Дата операции': '09.09.2019 14:58:41', 'Статус': 'OK', 'Сумма операции': 600.0}]

        result_date = [{'Дата операции': '09.09.2019 14:58:35', 'Статус': 'FAILED', 'Сумма операции': -100000.0},
                       {'Дата операции': '09.09.2019 14:58:41', 'Статус': 'OK', 'Сумма операции': 600.0}]

        date_range = (datetime.date(2019, 9, 1), datetime.date(2019, 9, 9))
        self.assertEqual(filter_date_transactions(date, date_range), result_date)


class TestTotalUserExpensesReceipts(unittest.TestCase):
    """ Тест общая сумма расходов и общая сумма поступлений """

    def test_total_user_expenses(self):
        data = [{'Дата операции': '09.09.2019 14:58:35', 'Статус': 'FAILED', 'Сумма операции': -100000.0},
                {'Дата операции': '09.09.2019 14:58:36', 'Статус': 'FAILED', 'Сумма операции': -600.0},
                {'Дата операции': '09.09.2019 14:58:37', 'Статус': 'OK', 'Сумма операции': -564.0},
                {'Дата операции': '09.09.2019 14:58:38', 'Статус': 'OK', 'Сумма операции': -800.0},
                {'Дата операции': '09.09.2019 14:58:39', 'Статус': 'OK', 'Сумма операции': -100000.0},
                {'Дата операции': '09.09.2019 14:58:40', 'Статус': 'FAILED', 'Сумма операции': 600.0},
                {'Дата операции': '09.09.2019 14:58:41', 'Статус': 'OK', 'Сумма операции': 600.0}]

        result = total_user_expenses(data)
        self.assertEqual(result, 101364.0)

    def test_total_user_receipts(self):
        data = [{'Дата операции': '09.09.2019 14:58:35', 'Статус': 'FAILED', 'Сумма операции': -100000.0},
                {'Дата операции': '09.09.2019 14:58:36', 'Статус': 'FAILED', 'Сумма операции': -600.0},
                {'Дата операции': '09.09.2019 14:58:37', 'Статус': 'OK', 'Сумма операции': -564.0},
                {'Дата операции': '09.09.2019 14:58:38', 'Статус': 'OK', 'Сумма операции': -800.0},
                {'Дата операции': '09.09.2019 14:58:39', 'Статус': 'OK', 'Сумма операции': -100000.0},
                {'Дата операции': '09.09.2019 14:58:40', 'Статус': 'FAILED', 'Сумма операции': 600.0},
                {'Дата операции': '09.09.2019 14:58:41', 'Статус': 'OK', 'Сумма операции': 600.0}]

        result = total_user_receipts(data)
        self.assertEqual(result, 600.0)


class TestAPI(unittest.TestCase):
    """ Тест получения курса валют """

    @patch('src.utils.requests.get')
    def test_get_currency_rate(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'result': 'success', 'rates': {'RUB': 90.5}}
        mock_get.return_value = mock_response

        rate = get_currency_rate('USD')
        self.assertEqual(rate, 90.5)


if __name__ == '__main__':
    unittest.main()
