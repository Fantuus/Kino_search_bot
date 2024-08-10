
from real_core.database.models import Eating

async def find_dates(user_id):
    dates = await Eating.filter(user_id=user_id).order_by('-date').distinct().values_list('date', flat=True)
    # await cur.execute("SELECT date FROM eating where user_id = %s GROUP BY date ORDER BY date DESC", user_id)
    res = []
    for date in dates:
        res.append(date)
    return res

async def find_dates_in_month(user_id, date_min, date_max):  #max невключительно
    dates = await Eating.filter(user_id=user_id, date__gte=date_min, date__lt=date_max).order_by('date').distinct().values_list('date', flat=True)
    # await cur.execute("SELECT date FROM eating where user_id = %s AND date >= %s AND date < %s GROUP BY date ORDER BY date ASC",(user_id, date_min, date_max))
    res = []
    for date in dates:
        res.append(date)
    return res
