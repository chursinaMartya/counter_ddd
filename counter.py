from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from core import get_ddd, get_percents, get_service_day


def main():
    # запрос данных от пользователя, пользователь вводит дату дембеля
    while True:
        my_date = input(
            'Введите дату дембеля в формате: дд/мм/гггг или нажмите Enter для выхода '
            )
        try:
            if my_date == '':
                raise SystemExit
            if my_date == 'admin':
                my_date = '11/11/2027'
            my_date = datetime.strptime(my_date, '%d/%m/%Y')
            my_date = my_date.replace(hour = 6, tzinfo=ZoneInfo('Europe/Moscow'))
        except ValueError:
            print('Что-то пошло не так!')
            print('Введите строго в формате: дд/мм/гггг')
            continue
        else:
            break

    SERVICE_DAYS = 365
    current_datetime = datetime.now(ZoneInfo('Europe/Moscow'))
    start_date = my_date - timedelta(days=SERVICE_DAYS)
    # сколько до дембеля осталось
    days, hours, minutes, seconds = get_ddd(my_date, current_datetime)
    # процентов службы пройдено
    percents = get_percents(start_date, my_date, current_datetime)
    # какой сегодня день службы из 365
    current_service_day = get_service_day(start_date, current_datetime)

    # вывод подсчётов для пользователя
    print('До дембеля осталось:')
    print(f'    дней: {days}')
    print(f'    часов: {hours}')
    print(f'    минут: {minutes}')
    print(f'    секунд: {seconds}')
    print(f'Сегодня день {current_service_day} из {SERVICE_DAYS}.')
    print(f'Вы прошли {percents}% службы.')


if __name__ == '__main__':
    main()
