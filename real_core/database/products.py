from real_core.database.models import Eating, Users

async def get_my_products_from_db(user_id):
    products = await Users.filter(user_id=user_id).first()
    products = products.product_dictionary
    return products

async def update_my_products_from_db(user_id, product_dictionary):
    await Users.filter(user_id=user_id).update(product_dictionary=product_dictionary)
