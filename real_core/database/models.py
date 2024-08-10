import asyncio
from tortoise import Tortoise, fields
from tortoise.models import Model


class Eating(Model):
    id = fields.IntField(pk=True)
    user_id = fields.IntField()
    date = fields.DateField()
    num_in_day = fields.IntField()
    bjym = fields.TextField()


class Users(Model):
    id = fields.IntField(pk=True)
    user_id = fields.IntField()
    time_zone = fields.TextField(default='+3')
    time_delta = fields.TextField(default='0')
    time_offset = fields.TextField(default='3')
    status_notification = fields.IntField(default=1)
    time_notification_local = fields.TextField(default='23')
    time_offset_notification_utc = fields.TextField(default='20')
    subscribe_until = fields.DateField()
    status_subscribe = fields.IntField(default=1)
    num_of_subscribes = fields.IntField(default=0)
    first_start = fields.DateField()
    username = fields.TextField()
    first_name = fields.TextField()
    last_name = fields.TextField()
    product_dictionary = fields.TextField()
    blocked_by_user = fields.IntField(default=0)

class Payments(Model):
    id = fields.IntField(pk=True)
    user_id = fields.IntField()
    ind_id = fields.IntField()
    date = fields.DateField()
    success = fields.IntField(default=0)
