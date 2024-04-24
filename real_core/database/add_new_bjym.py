import asyncio
import aiomysql
import datetime
from real_core.database.convert_data import user_input_to_add_db
from real_core.database.convert_data import count_num_in_day

async def insert_into_table(pool, user_id, temp_data_user_id):
    date = temp_data_user_id['date']
    num_in_day = int(temp_data_user_id['num_in_day'])
    bjym = temp_data_user_id['bjym'].rstrip()

    full_data = [user_id, date, num_in_day, bjym]
    need_update = False
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT COUNT(id) FROM eating WHERE user_id = %s AND date = %s AND num_in_day = %s", (user_id, date, num_in_day))
            count = await cur.fetchone()
            print(count)
            if count[0] == 0:
                print('вставка num_in_day -', type(num_in_day), num_in_day)
                await cur.execute("INSERT INTO eating (user_id, date, num_in_day, bjym) VALUES (%s, %s, %s, %s)", (user_id, date, num_in_day, bjym))
                await conn.commit()
            else:
                full_data = [full_data[-1], *full_data[:-1]]
                if bjym == '':
                    count_num = await count_num_in_day(pool, user_id, date)
                    print('параметры в удалении:')
                    print('user_id -', type(user_id), user_id)
                    print('date -', type(date), date)
                    print('num_in_day -', type(num_in_day), num_in_day)
                    await cur.execute("DELETE FROM eating WHERE user_id = %s AND date = %s AND num_in_day = %s", (user_id, date, num_in_day))
                    await conn.commit()
                    for num in range(int(num_in_day) + 1, count_num + 1):
                        print('обновление num_in_day -', type(num_in_day), num_in_day)
                        await cur.execute(
                            "UPDATE eating SET num_in_day = %s WHERE user_id = %s AND date = %s AND num_in_day = %s",
                            (num - 1, user_id, date, num))
                    await conn.commit()
                else:
                    await cur.execute(
                        "UPDATE eating SET bjym = %s WHERE user_id = %s AND date = %s AND num_in_day = %s",
                        (bjym, user_id, date, num_in_day))
                    await conn.commit()


        # async with pool.acquire() as conn:
        #     async with conn.cursor() as cur:
        #         await conn.begin()  # Начать транзакцию
        #         try:
        #             for num in range(int(num_in_day) + 1, count_num + 1):
        #                 await cur.execute(
        #                     "UPDATE eating SET num_in_day = %s WHERE user_id = %s AND date = %s AND num_in_day = %s",
        #                     (num - 1, *full_data[1:-1], num))
        #             await conn.commit()  # Фиксировать изменения в транзакции
        #         except Exception as e:
        #             await conn.rollback()  # Откатить транзакцию в случае ошибки
        #             raise e  # Вызвать исключение для обработки ошибки


