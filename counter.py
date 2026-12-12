from datetime import datetime
from zoneinfo import ZoneInfo


# функция которая считает количество оставшихся дней до дембеля
def get_ddd(dmb_date_str):

    today = datetime.now(ZoneInfo('Europe/Moscow'))
    dmb_date_datetime = dmb_date_str.replace(hour=6)

    dmb_date_datetime = dmb_date_datetime.replace(
        tzinfo=ZoneInfo('Europe/Moscow')
        )
    
    dmb = dmb_date_datetime - today
    days = dmb.days
    hours = dmb.seconds // 3600
    
    return days, hours


# функция которая считает сколько процентов службы пройдено
def get_percents(ddd):
    have_done = YEAR - ddd
    percents_done = have_done / YEAR * 100
    rounded_percents = round(percents_done, 1)
    
    return rounded_percents


# пользователь вводит дату дембеля
while True:
    my_date = input('Введите дату дембеля в формате: d/m/Y ')
    try:
        my_date = datetime.strptime(my_date, '%d/%m/%Y')
        if my_date is str:
            raise ValueError
        
    except ValueError:
        print('Что-то пошло не так!')
        print('Введите строго в формате: дд/мм/гггг')

        continue

    else:
        break

# константа срока службы
YEAR = 365
# количество дней и часов до дембеля (ддд)
days, hours = get_ddd(my_date)
# процентов службы пройдено
percents = get_percents(days)

# вывод подсчётов для пользователя
print(f'До дембеля осталось {days} дней {hours} часов.')
print(f'Вы прошли {percents}% службы.')