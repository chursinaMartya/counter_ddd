from datetime import datetime


# функция которая считает количество оставшихся дней до дембеля
def get_ddd(dmb_date_str):
    '''
    из полученной даты дембеля вычитается текущая дата
    и возвращается количество дней до дембеля
    '''
    dmb_date_datetime = datetime.strptime(dmb_date_str, '%d/%m/%Y')
    today = datetime.today()
    ddd = (dmb_date_datetime - today).days
    
    return ddd


# функция которая считает сколько процентов службы пройдено
def get_percents(ddd):
    '''
    находится процент от количества отслуженных дней,
    с округлением до 1 знака после запятой
    '''
    have_done = YEAR - ddd
    percents_done = have_done / YEAR * 100
    rounded_percents = round(percents_done, 1)
    
    return rounded_percents


# пользователь вводит дату дембеля
my_date = input('Введите дату дембеля в формате: d/m/Y ')

# константа срока службы
YEAR = 365
# количество дней до дембеля (ддд)
ddd = get_ddd(my_date)
# процентов службы пройдено
percents = get_percents(ddd)

# вывод подсчётов для пользователя
print(f'До дембеля осталось {ddd} дней!')
print(f'Вы прошли {percents}% службы.')