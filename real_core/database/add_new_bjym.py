from real_core.database.models import Eating

async def insert_into_table(user_id, date, num_in_day, bjym):
    count = await Eating.filter(user_id=user_id, date=date, num_in_day=num_in_day).count()
    # await cur.execute("SELECT COUNT(id) FROM eating WHERE user_id = %s AND date = %s AND num_in_day = %s",(user_id, date, num_in_day))
    if count == 0:
        await Eating.create(user_id=user_id, date=date, num_in_day=num_in_day, bjym=bjym)
        # await cur.execute("INSERT INTO eating (user_id, date, num_in_day, bjym) VALUES (%s, %s, %s, %s)",(user_id, date, num_in_day, bjym))
    else:
        if bjym == '':   #проверятеся на ранних этапах и теперь не удаляется при редактировании
            # count_num = await count_num_in_day(date, user_id)
            await Eating.filter(user_id=user_id, date=date, num_in_day=num_in_day).delete()
            # for num in range(int(num_in_day) + 1, count_num + 1):
            #     await Eating.filter(user_id=user_id, date=date, num_in_day=num).update(num_in_day=num - 1)
        else:
            await Eating.filter(user_id=user_id, date=date, num_in_day=num_in_day).update(bjym=bjym)
    # await cur.execute("UPDATE eating SET bjym = %s WHERE user_id = %s AND date = %s AND num_in_day = %s",(bjym, user_id, date, num_in_day))



async def delete_eating_from_table(user_id, date, num_in_day):
    await Eating.filter(user_id=user_id, date=date, num_in_day=num_in_day).delete()
