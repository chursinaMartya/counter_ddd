from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


# функция которая считает количество оставшихся дней до дембеля
def get_ddd(dmb_date_str):

    dmb_date_datetime = dmb_date_str.replace(hour=6)

    dmb_date_datetime = dmb_date_datetime.replace(
        tzinfo=ZoneInfo('Europe/Moscow')
        )
    
    dmb = dmb_date_datetime - TODAY
    days = dmb.days
    hours = dmb.seconds // 3600
    minutes = (dmb.seconds % 3600) // 60
    seconds = dmb.seconds % 60
    
    return days, hours, minutes, seconds


# функция которая считает сколько процентов службы пройдено
def get_percents(ddd):
    have_done = YEAR - ddd
    percents_done = have_done / YEAR * 100
    rounded_percents = round(percents_done, 1)
    
    return rounded_percents


# функция которая считает, какой сегодня день службы
def get_service_day(start_day, now):
    passed_days = (now - start_day).days
    service_day = passed_days + 1
    return service_day


# запрос данных от пользователя, пользователь вводит дату дембеля
while True:
    my_date = input(
        'Введите дату дембеля в формате: дд/мм/гггг или введите q чтобы выйти '
        )
    try:
        if my_date.lower() == 'q':
            raise SystemExit
        if my_date == 'admin':
            my_date = '11/11/2027'

        my_date = datetime.strptime(my_date, '%d/%m/%Y')
        my_date = my_date.replace(tzinfo=ZoneInfo('Europe/Moscow'))
        
    except ValueError:
        print('Что-то пошло не так!')
        print('Введите строго в формате: дд/мм/гггг')

        continue

    else:
        break

YEAR = 365
TODAY = datetime.now(ZoneInfo('Europe/Moscow'))
START_DATE = my_date - timedelta(days=365)
# сколько до дембеля осталось
days, hours, minutes, seconds = get_ddd(my_date)
# процентов службы пройдено
percents = get_percents(days)
# какой сегодня день службы из 365
current_service_day = get_service_day(START_DATE, TODAY)

# вывод подсчётов для пользователя
print('До дембеля осталось:')
print(f'    дней: {days}')
print(f'    часов: {hours}')
print(f'    минут: {minutes}')
print(f'    секунд: {seconds}')
print(f'Сегодня день {current_service_day} из 365.')
print(f'Вы прошли {percents}% службы.')
