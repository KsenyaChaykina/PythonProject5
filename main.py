from src.reports import spending_by_category
from src.services import get_transactions_by_name
from src.utils import reading_transactions
from src.views import main_view


def main():
    print("Добро пожаловать в приложение для анализа транзакций.")
    while True:
        print("Ввыберете раздел: События, Сервисы или Отчеты")
        """ Ввод раздела """
        user_range = input()
        if user_range == "События":
            print("Вы выбрали категорию События.")
            return main_view()
            break
        if user_range == "Сервисы":
            print("Вы выбрали категорию Сервисы. Вывожу переводы физическим лицам:")
            return get_transactions_by_name(reading_transactions())
            break
        if user_range == "Отчеты":
            print("Вы выбрали категорию Отчеты.")
            print("Введите категорию:")
            input_1 = input()
            print("Введите дату в формате 'YYYY-MM-DD':")
            input_2 = input()
            return f"Траты по категории {input_1} = {spending_by_category(reading_transactions(), input_1, input_2)}"
            break

    return ""


if __name__ == "__main__":
    print(main())
