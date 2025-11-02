import os

from utils import utils


def main():
    filepath = input('Введите имя файла с транзакциями: ')
    data_path = fr'transactions\{filepath}.json'

    if not os.path.exists(data_path):
        print(f'INFO: Файл не найден. Запрашиваю данные у банка.')
        OPERATIONS_URL = "https://www.jsonkeeper.com/b/VK9M"
        data, info = utils.get_operations_url(OPERATIONS_URL)
        if not data:
            print(info)
            exit(0)
        else:
            print(info)
        data_path = utils.write_operations_data(filepath, data)

    if os.path.exists(data_path):
        print("Файл загружен введите необходимые данные: ")
        operations_num = int(input('Введите количество желаемых операций: '))
        operations_order = input('Тип сортировки:\nсначала старые - 1\nсначала новые - 2\nВаш выбор: ')
        if operations_order not in ['1', '2']:
            print(f'Выбрана сортировка по умолчанию (сначала старые)')
        operations_all = utils.get_operations_local(data_path)
        operations_executed = utils.get_operations_executed(operations_all)
        operations_from = utils.get_operations_from(operations_executed)
        operations_sort = utils.get_operations_sort_num(operations_from, operations_num, operations_order)
        operations_formatted = utils.get_operations_formatted(operations_sort)
        [print(operation) for operation in operations_formatted]
    else:
        print(f'Ошибка сохранения файла!')


if __name__ == '__main__':
    main()
