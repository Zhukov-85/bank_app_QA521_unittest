# 1е импорты это то, что поставляется с python
import json
from datetime import datetime

# 2е импорты это то, что установлено дополнительно
import requests


def get_operations_url(url):
    """
    Функция которая отвечает за получение данных по переданному url-адресу
    :param url:
        str - строка с адресом ресурса
    :return:
        tuple - (полученные данные либо NONE, Статус код запроса)
    """
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json(), "INFO: Данные получены успешно!\n"
        return None, f'INFO: ошибка status_code: {response.status_code}\n'
    except requests.exceptions.ConnectionError:
        return None, f'INFO: ошибка status_code: requests.exceptions.ConnectionError'
    except requests.exceptions.JSONDecodeError:
        return None, f'INFO: ошибка status_code: requests.exceptions.JSONDecodeError'


def write_operations_data(filepath, data):
    with open(fr'transactions\{filepath}.json', 'w', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, indent=2)
        print(fr'Данные записаны успешно! Путь к файлу: transactions\{filepath}.json')
    return fr'transactions\{filepath}.json'


def get_operations_local(filepath):
    with open(filepath, 'r', encoding='utf-8') as fp:
        operations_all = json.load(fp)
    return operations_all


def get_operations_executed(operations_all):
    operations_executed = []
    for operation in operations_all:
        if 'state' in operation:
            if operation['state'] == 'EXECUTED':
                operations_executed.append(operation)
    return operations_executed


def get_operations_from(operations_executed):
    operations_from = []
    for operation in operations_executed:
        if 'from' in operation:
            operations_from.append(operation)
    return operations_from


def get_operations_sort_num(operations_from, operations_num=5, order='1'):
    if order == '1':
        param = False
    else:
        param = True
    operations_sort = sorted(operations_from, key=lambda operation: operation['date'], reverse=param)
    operations_sort_num = operations_sort[:operations_num]
    return operations_sort_num


def get_operations_formatted(operations_sort_num):
    operations_formatted = []
    for operation in operations_sort_num:
        date = datetime.strptime(operation['date'], "%Y-%m-%dT%H:%M:%S.%f").strftime('%d.%m.%Y - %H:%M:%S')
        description = operation['description']
        payer = operation['from'].split()
        payment_type = payer.pop(-1)
        if payer[0] == 'Счет':
            payment_type = f'**{payment_type[-4:]}'
        else:
            payment_type = f'{payment_type[:4]} {payment_type[4:6]}** **** {payment_type[-4]}'
        payer = ' '.join(payer)
        recipient_account = operation['to'].split()
        if len(recipient_account) == 2:
            recipient = f'{operation['to'].split()[0]} **{operation['to'][-4:]}'
        else:
            recipient = f' {operation['to'].split()[0]} {operation['to'].split()[1]} **{operation['to'][-4:]}'

        operation_amount = f'{operation['operationAmount']['amount']} {operation['operationAmount']['currency']['name']}'
        operations_formatted.append(
            f'{date}\n{description}\n{payer} {payment_type}->{recipient}\n{operation_amount}\n'
        )
    return operations_formatted
