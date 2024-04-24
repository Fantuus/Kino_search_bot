import asyncio
from tortoise import Tortoise, fields
from tortoise.models import Model

class Eating(Model):
    id = fields.IntField(pk=True)
    user_id = fields.IntField()
    date = fields.DateField()
    num_in_day = fields.IntField()
    bjym = fields.TextField()

async def fetch_eating_data():
    try:
        await Tortoise.init(
            db_url='mysql://root:lqsMY@localhost:3306/bot_bjym',
            modules={'models': ['__main__']},
        )
        await Tortoise.generate_schemas()

        eating_items = await Eating.all().values()
        for item in eating_items:
            print(item)

    finally:
        await Tortoise.close_connections()

asyncio.run(fetch_eating_data())
