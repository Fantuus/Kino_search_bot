import asyncio
import datetime
from real_core.database.find_dates_from_db import find_dates, find_dates_in_month


dict_month_num_to_text = {
    1: 'Январь',
    2: 'Февраль',
    3: 'Март',
    4: 'Апрель',
    5: 'Май',
    6: 'Июнь',
    7: 'Июль',
    8: 'Август',
    9: 'Сентябрь',
    10: 'Октябрь',
    11: 'Ноябрь',
    12: 'Декабрь',
}

dict_month_text_to_num = {
    'Январь': 1,
    'Февраль': 2,
    'Март': 3,
    'Апрель': 4,
    'Май': 5,
    'Июнь': 6,
    'Июль': 7,
    'Август': 8,
    'Сентябрь': 9,
    'Октябрь': 10,
    'Ноябрь': 11,
    'Декабрь': 12,
}


async def transform_date_to_ru(ymd):
    ymd = str(ymd)
    return f'{ymd[8:]}.{ymd[5:7]}.{ymd[:4]}'

async def transform_date_to_en(dmy):
    return f'{dmy[6:]}-{dmy[3:5]}-{dmy[:2]}'



async def get_dates_all(pool, user_id):
    dates = await find_dates(pool, user_id)
    for i in range(len(dates)):
        dates[i] = await transform_date_to_ru(dates[i])

    today_date = datetime.date.today()
    today_date = await transform_date_to_ru(today_date)
    today_text = 'Сегодня ' + today_date
    if today_date in dates[:2]:
        tod = dates.index(today_date)
        dates[tod] = today_text
    else:
        dates.insert(0, today_text)

    yesterday_date = datetime.date.today() - datetime.timedelta(days=1)
    yesterday_date = await transform_date_to_ru(yesterday_date)
    yesterday_text = 'Вчера ' + yesterday_date
    if yesterday_date in dates[:2]:
        yest = dates.index(yesterday_date)
        dates[yest] = yesterday_text
    else:
        dates.insert(1, yesterday_text)
    return dates




async def group_dates_and_month(pool, user_id):
    dates = await find_dates(pool, user_id)
    print(dates)
    months_for_user = []
    for date in dates:
        if [date.month, date.year] not in months_for_user:
            months_for_user.append([date.month, date.year])
    for ind, [month, year] in enumerate(months_for_user):
        months_for_user[ind] = dict_month_num_to_text[month] + ' ' + str(year)

    today_date = datetime.date.today()
    today_date = await transform_date_to_ru(today_date)
    today_text = 'Сегодня ' + today_date
    months_for_user.insert(0, today_text)

    yesterday_date = datetime.date.today() - datetime.timedelta(days=1)
    yesterday_date = await transform_date_to_ru(yesterday_date)
    yesterday_text = 'Вчера ' + yesterday_date
    months_for_user.insert(1, yesterday_text)

    # for i in months_for_user[2:]:
    #     print()
    #     print(i)
    #     await get_dates_in_month(pool, user_id, i)
    return months_for_user


async def get_dates_in_month(pool, user_id, month_year):  #month_year = Апрель 2024
    month = month_year[:-5]
    month = dict_month_text_to_num[month]
    year = int(month_year[-4:])

    date_min = datetime.date(year, month, 1)
    date_max = datetime.date(year, (month+1)%12, 1)
    print(date_min)
    print(date_max)
    # print(month, '     ',year)
    # print()
    dates_for_pc = await find_dates_in_month(pool, user_id, date_min, date_max)
    print(dates_for_pc)
    dates_for_user = []
    for date in dates_for_pc:
        date_ru = await transform_date_to_ru(date)
        if date_ru[0] == '0':
            date_ru = date_ru[1]
        else:
            date_ru = date_ru[:2]
        dates_for_user.append(date_ru)
    print(dates_for_user)
    return dates_for_user

