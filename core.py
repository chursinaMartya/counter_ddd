# функция которая считает количество оставшихся дней до дембеля
def get_ddd(dmb_date_str, now):
    dmb = dmb_date_str - now
    days = dmb.days
    hours = dmb.seconds // 3600
    minutes = (dmb.seconds % 3600) // 60
    seconds = dmb.seconds % 60
    return days, hours, minutes, seconds


# функция которая считает сколько процентов службы пройдено
def get_percents(start_day, dmb_date, now):
    total_time = dmb_date - start_day
    passed_time = now - start_day

    total_seconds = total_time.total_seconds()
    if total_seconds == 0:
        raise ValueError('Дата начала службы не может совпадать с датой дембеля')
    passed_seconds = passed_time.total_seconds()

    percents_done = round(passed_seconds / total_seconds * 100, 1)
    return percents_done


# функция которая считает, какой сегодня день службы
def get_service_day(start_day, now):
    passed_days = (now - start_day).days
    service_day = passed_days + 1
    return service_day