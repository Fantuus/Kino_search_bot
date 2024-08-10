from real_core.database.models import Payments
from real_core.data_processing.bjym_edit_from_user import get_local_date
import random


async def generate_ind_id_for_user(user_id, ind_id=10000):
    date = await get_local_date(user_id)
    count = await Payments.filter().count()
    if count != 0:
        ind_id = await Payments.all().order_by('-id').first()
        ind_id = ind_id.ind_id
    ind_id += random.randint(50, 100)
    print('generate ind_id:', ind_id)
    await Payments.create(user_id=user_id, ind_id=ind_id, date=date)
    return ind_id


async def get_user_id_by_ind_id(ind_id):
    payment = await Payments.filter(ind_id=ind_id).first()
    user_id = payment.user_id
    return user_id


async def set_success_true(ind_id):
    await Payments.filter(ind_id=ind_id).update(success=1)
