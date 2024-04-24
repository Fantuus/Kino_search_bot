async def find_dates(pool, user_id):
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT date FROM eating where user_id = %s GROUP BY date ORDER BY date DESC", user_id)
            rows = await cur.fetchall()
            res = []
            for row in rows:
                res.append(row[0])
            return res

async def find_dates_in_month(pool, user_id, date_min, date_max):  #max невключительно
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT date FROM eating where user_id = %s AND date >= %s AND date < %s GROUP BY date", (user_id, date_min, date_max))
            rows = await cur.fetchall()
            # print('from table')
            res = []
            for row in rows:
                res.append(row[0])
            # print(res)
            return res
