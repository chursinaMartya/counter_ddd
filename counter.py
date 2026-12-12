from datetime import datetime
from zoneinfo import ZoneInfo


# функция которая считает количество оставшихся дней до дембеля
def get_ddd(dmb_date_str):

    today = datetime.now(ZoneInfo('Europe/Moscow'))
    dmb_date = datetime.strptime(dmb_date_str, '%d/%m/%Y')
    dmb_date_datetime = dmb_date.replace(hour=6)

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
my_date = input('Введите дату дембеля в формате: d/m/Y ')

# константа срока службы
YEAR = 365
# количество дней и часов до дембеля (ддд)
days, hours = get_ddd(my_date)
# процентов службы пройдено
percents = get_percents(days)

# вывод подсчётов для пользователя
print(f'До дембеля осталось {days} дней {hours} часов.')
print(f'Вы прошли {percents}% службы.')