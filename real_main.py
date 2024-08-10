pool = None
a = None
from var import temporary_data


from aiogram import Bot, Dispatcher, F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import asyncio
import logging
import datetime
from real_core.handlers.basic import get_start, start_menu, get_eating_today, get_new_eating, get_new_eating_edit,\
    get_delete_eating_edit, get_edit_eating, \
    get_calendar, get_search, get_info_bot, get_eating_end_changing, get_eating_end_changing_empty, \
    get_is_limit_num_in_day,\
    get_eating_new_product, get_edit_eating_new_product, \
    get_day_of_calendar_cannot_change, get_day_of_calendar_can_change, \
    get_days_of_calendar_cannot_change, get_time_zone, get_time_delta, get_time_end, get_subscription_about, \
    get_subscription_pay, need_subscribe, get_start_from_unknown, choice_notification, set_notification, \
    get_my_products, my_products_add_before, my_products_add, my_products_del_before, my_products_del, \
    get_all_products_without_same, get_massa_for_eating_new_product
from real_core.settings import settings
from real_core.database.create_pool import create_pool
from real_core.database.convert_data import get_bjym_from_db, get_nums_in_day, get_max_num_in_day
from real_core.database.new_user import add_new_user, get_time_offset, get_status_subscription, \
    autoupdate_status_subscription_all, add_new_user, update_blocked_by_user
from real_core.database.to_user import print_restart_all

from real_core.data_processing.bjym_edit_from_user import get_local_date
from real_core.data_processing.dates_calendar import get_dates_in_month, transform_date_to_en, dict_month_text_to_num
from real_core.keyboards.reply import keyboard_start
from real_core.data_processing.print_to_user import get_all_bjym_to_user, get_one_bjym_to_user, delete_last_messages,\
    add_to_delete_later, remove_inline
from real_core.data_processing.about_user import timer_to_subscription_verification, timer_until_notification
from list_of_products import product_basic, product_basic_commands


state_text = ['Приёмы пищи',
              'Календарь',
              'Продукты',
              'Инструкция']

form_router = Router()


class Form(StatesGroup):
    start = State()

    set_time_update = State()
    set_time_zone = State()
    # set_time_delta = State()

    subscription_about = State()
    subscription_pay = State()

    notification = State()

    my_products = State()
    my_products_add = State()
    my_products_del = State()

    eating_today = State()

    new_eating = State()
    new_eating_again = State()

    edit_eating = State()

    calendar = State()
    calendar_selected_month = State()
    calendar_select_eating = State()
    day_of_calendar = State()

    need_massa = State()

from tortoise import Tortoise


@form_router.message(CommandStart())
async def command_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    user_id = message.chat.id
    username = message.chat.username
    first_name = message.chat.first_name
    last_name = message.chat.last_name
    await add_new_user(user_id, username, first_name, last_name)
    await update_blocked_by_user(user_id, 0)
    await get_start(message)

@form_router.message(F.text == 'Главное меню')
async def return_to_start(message: Message, bot: Bot, state: FSMContext) -> None:
    global temporary_data
    await state.set_state(Form.start)
    # user_id = message.from_user.id
    user_id = message.chat.id
    if user_id in temporary_data:
        del temporary_data[user_id]
    await start_menu(message)
    
@form_router.message(Command(commands=['set_time_update']))
async def get_time_zone_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.set_time_update)
    await get_time_zone(message)


@form_router.message(Form.set_time_update)
async def get_time_delta_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.set_time_zone)
    await get_time_delta(message)

@form_router.message(Form.set_time_zone)
async def set_time_update_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_time_end(message)


@form_router.message(Command(commands=['subscription']))
async def get_subscription_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.subscription_about)
    await get_subscription_about(message)

@form_router.message(Form.subscription_about, F.text == 'Создать платёж')
async def get_subscription_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_subscription_pay(message, cost=1)


@form_router.message(Command(commands=['notification']))
async def notification_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.notification)
    await choice_notification(message)

@form_router.message(Form.notification)
async def set_time_update_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await set_notification(message)

@form_router.message(Form.set_time_update)
async def get_time_delta_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.set_time_zone)
    await get_time_delta(message)

@form_router.message(Form.set_time_zone)
async def set_time_update_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_time_end(message)

@form_router.message(Form.my_products_add) #Остальные блоки изменения продуктов ниже
async def set_my_products_handler(message: Message, state: FSMContext, bot: Bot) -> None:
    user_id = message.chat.id
    sent_message, status = await my_products_add(message, user_id)
    if status == 'end':
        await state.set_state(Form.my_products)
        await delete_last_messages(message.chat.id, user_id, bot)
    else: #status == 'again'
        await delete_last_messages(message.chat.id, user_id, bot)
        await add_to_delete_later(user_id, sent_message)

@form_router.message(lambda message: message.text.startswith('/'))
async def get_all_products_handler(message: Message, state: FSMContext) -> None:
    if (await state.get_state() == Form.edit_eating) or (await state.get_state() == Form.new_eating):
        global temporary_data
        user_id = message.chat.id
        old_state = await state.get_state()
        await state.set_state(Form.need_massa)
        command = message.text
        prod_name = temporary_data[user_id]['products']['command_to_bjy_and_name'][command]['name']
        bjy = temporary_data[user_id]['products']['command_to_bjy_and_name'][command]['bjy']
        temporary_data[user_id]['need_massa'] = {'command': command, 'name': prod_name, 'bjy': bjy, 'old_state': old_state}
        await message.answer(f'Введите массу для {prod_name}')
    else:
        await message.answer(f'Работает только при добавлении приёма пищи')



@form_router.message(Form.need_massa)
async def get_massa_for_eating_new_product_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    user_id = message.chat.id
    sent_message, bjym, status = await get_massa_for_eating_new_product(message, user_id)
    if status == 'end':
        old_state = temporary_data[user_id]['need_massa']['old_state']
        del temporary_data[user_id]['need_massa']
        # if old_state == Form.new_eating:      #Если было добавление нового приёма пищи сегодня или заполнить заново из боих мест
        await get_eating_new_product_choice(message, state, bot, bjym=bjym)
        # elif old_state == Form.edit_eating: #Если было "Добавить продукт в этот приём пищи"
        #     print('need_mas')
        #     await get_eating_new_product_choice(message, state, bot, bjym=bjym)
    else:  # status == 'again'
        await delete_last_messages(message.chat.id, user_id, bot)
        await add_to_delete_later(user_id, sent_message)


@form_router.message(Form.start, F.text == state_text[0])  #Приёмы пищи
async def get_eating_today_choice_new_or_edit(message: Message, state: FSMContext, date=0) -> None:
    user_id = message.chat.id
    if await get_status_subscription(user_id) != 1:
        await need_subscribe(message)
        return #дальше не идём
    print('ALARM', date)
    global temporary_data
    if date == 0:
        date = await get_local_date(user_id)
    print(date)
    nums_in_day = await get_nums_in_day(date, user_id)
    temporary_data[user_id] = {'date': date, 'bjym': ''}   #, 'num_in_day': num_in_day, 'bjym': ''}
    await state.set_state(Form.eating_today)
    sent_message = await get_eating_today(message, nums_in_day)
    await add_to_delete_later(user_id, sent_message)

@form_router.message(Form.eating_today, F.text == 'Добавить приём пищи')
async def get_new_eating_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    global temporary_data
    user_id = message.chat.id
    await get_all_products_without_same(message, user_id)    #temporary_data[user]['products']
    if 'num_in_day' not in temporary_data[user_id]:
        date = temporary_data[user_id]['date']
        num_in_day = await get_max_num_in_day(date, user_id) + 1
        temporary_data[user_id].update({'date': date, 'num_in_day': num_in_day, 'bjym': ''})
    else:
        date = temporary_data[user_id]['date']
    count_num_in_day_max = await get_max_num_in_day(date, user_id)
    if count_num_in_day_max < 20:
        await state.set_state(Form.new_eating)
        await get_new_eating(message, user_id, temporary_data[user_id], bot)
    else:
        await state.set_state(Form.start)
        await get_is_limit_num_in_day(message)
    await delete_last_messages(message.chat.id, user_id, bot)

@form_router.message(F.text == 'Закончить')
async def get_eating_end_changing_choice(message: Message, state: FSMContext, bot: Bot, user_id=None) -> None:
    global temporary_data
    if user_id == None:
        user_id = message.chat.id
    print('     ', temporary_data[user_id])
    await state.set_state(Form.start)
    date_edit = temporary_data[user_id]['date']
    num_in_day_edit = temporary_data[user_id]['num_in_day']

    date_last_today = await get_local_date(user_id)
    num_in_day_last_today = await get_max_num_in_day(date_last_today, user_id) + 1

    date_last_yesterday = await get_local_date(user_id) - datetime.timedelta(days=1)
    num_in_day_last_yesterday = await get_max_num_in_day(date_last_yesterday, user_id) + 1

    # новейший пустой не создастся, а старые удалятся в else
    if (temporary_data[user_id]['bjym'] == '') and \
            (((date_edit == date_last_today) and (num_in_day_edit == num_in_day_last_today)) or
             ((date_edit == date_last_yesterday) and (num_in_day_edit == num_in_day_last_yesterday))):
        await get_eating_end_changing_empty(message)
    else:
        await get_eating_end_changing(message, user_id, temporary_data[user_id])
    await delete_last_messages(message.chat.id, user_id, bot)
    del temporary_data[user_id]

@form_router.message(Form.new_eating, F.text == 'Заново заполнить приём пищи')
async def get_eating_again_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    global temporary_data
    await state.set_state(Form.new_eating)
    user_id = message.chat.id
    if 'last_mes' in temporary_data[user_id]:
        del temporary_data[user_id]['last_mes']
    temporary_data[user_id]['bjym'] = ''
    await get_new_eating_choice(message, state, bot)

@form_router.message(Form.new_eating) #текст с БЖУ
async def get_eating_new_product_choice(message: Message, state: FSMContext, bot: Bot, bjym = '') -> None:
    global temporary_data
    user_id = message.chat.id
    await remove_inline(bot, message)
    await state.set_state(Form.new_eating)
    if bjym == '': #Обычное добавление 1 2 3 4 рис
        sent_message = await get_eating_new_product(message, user_id, temporary_data[user_id])
    else: #Добавление через /potato, когда вводится только масса
        sent_message = await get_eating_new_product(message, user_id, temporary_data[user_id], bjym)
    await delete_last_messages(message.chat.id, user_id, bot)
    await add_to_delete_later(user_id, sent_message)




@form_router.message(Form.eating_today)#, F.text == '1 приём пищи')   #text == 1-5 приём пищи
async def get_edit_eating_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    global temporary_data
    user_id = message.chat.id
    date = temporary_data[user_id]['date']
    num_in_day = message.text.split()[0]
    temporary_data[user_id].update({'date': date, 'num_in_day': num_in_day, 'bjym': ''})
    print('выбран приём пищи:',num_in_day)
    await state.set_state(Form.edit_eating)
    await get_edit_eating(message, user_id, date, num_in_day)
    await delete_last_messages(message.chat.id, user_id, bot)


@form_router.message(Form.edit_eating, F.text == 'Добавить продукт в этот приём пищи')
async def get_edit_eating_new_product_choice(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.chat.id
    await get_all_products_without_same(message, user_id)    #temporary_data[user]['products']
    bjym = await get_bjym_from_db(user_id, temporary_data[user_id])
    temporary_data[user_id]['bjym'] = bjym
    await state.set_state(Form.edit_eating)
    await get_edit_eating_new_product(message)

@form_router.message(Form.edit_eating, F.text == 'Закончить')################3
async def get_edit_eating_end_changing_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    print('Этот код никогда не выполняется 1')
    await get_eating_end_changing_choice(message, state, bot)

@form_router.message(Form.edit_eating, F.text == 'Заново заполнить приём пищи')  #'Добавить приём пищи'
async def get_edit_eating_again_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    global temporary_data
    user_id = message.chat.id
    await get_all_products_without_same(message, user_id)    #temporary_data[user]['products']
    temporary_data[user_id]['bjym'] = ''
    # await state.set_state(Form.edit_eating)
    await state.set_state(Form.new_eating)  #было раньше так
    await get_new_eating_edit(message, user_id, temporary_data[user_id], bot)

@form_router.message(Form.edit_eating, F.text == 'Удалить приём пищи')
async def get_edit_eating_delete_products_choice(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.chat.id
    await state.set_state(Form.start)
    await get_delete_eating_edit(message, user_id, temporary_data[user_id])
    del temporary_data[user_id]

@form_router.message(Form.edit_eating) #текст с БЖУ
async def get_edit_eating_new_product_add_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    await state.set_state(Form.new_eating)
    await get_eating_new_product_choice(message, state, bot)
    # global temporary_data
    # user_id = message.chat.id
    # await remove_inline(bot, message)
    # await state.set_state(Form.new_eating)
    # sent_message = await get_eating_new_product(message, user_id, temporary_data[user_id])
    # await delete_last_messages(message.chat.id, user_id, bot)
    # await add_to_delete_later(user_id, sent_message)

@form_router.message(Form.start, F.text == state_text[1])  #Календарь
async def get_calendar_choice_day(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.chat.id
    if await get_status_subscription(user_id) != 1:
        await need_subscribe(message)
        return  # дальше не идём
    await state.set_state(Form.calendar)
    sent_message = await get_calendar(message)
    temporary_data[user_id] = {}
    await add_to_delete_later(user_id, sent_message)

@form_router.message(Form.calendar, F.text[:7] == 'Сегодня')
async def get_today_of_calendar_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    await state.set_state(Form.day_of_calendar)
    global temporary_data
    user_id = message.chat.id
    date = await transform_date_to_en(message.text[8:])
    temporary_data[user_id]['date'] = date
    print(temporary_data)
    await get_day_of_calendar_can_change(message, user_id, date)
    await delete_last_messages(message.chat.id, user_id, bot)

@form_router.message(Form.calendar, F.text[:5] == 'Вчера')
async def get_yesterday_of_calendar_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    await state.set_state(Form.day_of_calendar)
    global temporary_data
    user_id = message.chat.id
    date = await transform_date_to_en(message.text[6:])
    temporary_data[user_id]['date'] = date
    print(temporary_data)
    await get_day_of_calendar_can_change(message, user_id, date)
    await delete_last_messages(message.chat.id, user_id, bot)


@form_router.message(Form.day_of_calendar, F.text == 'Редактировать')
async def get_edit_eating_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.calendar_select_eating)
    user_id = message.chat.id
    date = temporary_data[user_id]['date']
    await get_eating_today_choice_new_or_edit(message, state, date=date)
    # await get_calendar_select_eating_for_change(message)


@form_router.message(Form.calendar) # месяц год      Апрель 2024
async def get_days_of_calendar_cannot_change_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    global temporary_data
    month_words, year = message.text.split()
    month = dict_month_text_to_num[month_words]
    await state.set_state(Form.calendar_selected_month)
    user_id = message.chat.id
    temporary_data[user_id].update({'month': month, 'year': int(year)})
    print(' ',temporary_data)
    dates = await get_dates_in_month(user_id, message.text)
    sent_message = await get_days_of_calendar_cannot_change(message, dates)
    await delete_last_messages(message.chat.id, user_id, bot)
    await add_to_delete_later(user_id, sent_message)

@form_router.message(Form.calendar_selected_month) # выбор конкретной даты
async def get_day_of_calendar_cannot_change_choice(message: Message, state: FSMContext, bot: Bot) -> None:
    global temporary_data
    await state.set_state(Form.start)
    user_id = message.chat.id
    day = int(message.text)
    month = temporary_data[user_id]['month']
    year = temporary_data[user_id]['year']
    date = datetime.date(year, month, day)
    await get_day_of_calendar_cannot_change(message, user_id, date)
    await delete_last_messages(message.chat.id, user_id, bot)
    del temporary_data[user_id]


@form_router.message(Form.start, F.text == state_text[2]) #Продукты
async def get_search_choice(message: Message, state: FSMContext) -> None:
    user_id = message.chat.id
    if await get_status_subscription(user_id) != 1:
        await need_subscribe(message)
        return  # дальше не идём
    await get_search(message)
    global temporary_data
    await state.set_state(Form.my_products)
    user_id = message.chat.id
    temporary_data[user_id] = {}
    await get_my_products(message, user_id)

@form_router.message(Form.my_products, F.text == 'Добавить продукт')
async def set_my_products_before_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.my_products_add)
    await my_products_add_before(message)

# @form_router.message(Form.my_products_add)   Этот блок вызывается выше
# async def set_my_products_handler(message: Message, state: FSMContext, bot: Bot) -> None:
#     user_id = message.chat.id
#     sent_message, status = await my_products_add(message, user_id)
#     if status == 'end':
#         await state.set_state(Form.my_products)
#         await delete_last_messages(message.chat.id, user_id, bot)
#     else: #status == 'again'
#         await delete_last_messages(message.chat.id, user_id, bot)
#         await add_to_delete_later(user_id, sent_message)


@form_router.message(Form.my_products, F.text == 'Удалить продукт')
async def del_my_products_before_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.my_products_del)
    user_id = message.chat.id
    await my_products_del_before(message, user_id)

@form_router.message(Form.my_products_del)
async def set_my_products_handler(message: Message, state: FSMContext, bot: Bot) -> None:
    user_id = message.chat.id
    sent_message = await my_products_del(message, user_id)
    await delete_last_messages(message.chat.id, user_id, bot)
    await add_to_delete_later(user_id, sent_message)





@form_router.message(Form.start, F.text == state_text[3]) #Инструкция
async def get_info_bot_and_start(message: Message, state: FSMContext, bot: Bot) -> None:
    global a
    a = 10
    user_id = message.chat.id
    if await get_status_subscription(user_id) != 1:
        await need_subscribe(message)
        return  # дальше не идём
    await state.set_state(Form.start)
    await get_info_bot(message, bot)



@form_router.message()
async def unknown_command(message: Message, state: FSMContext) -> None:
    global temporary_data
    await state.set_state(Form.start)
    user_id = message.chat.id
    if user_id in temporary_data:
        del temporary_data[user_id]
    await get_start_from_unknown(message)


@form_router.callback_query(lambda c: c.data == 'Главное меню inline')
async def inline_button_handler(callback_query: CallbackQuery, state: FSMContext, bot: Bot) -> None:
    message = callback_query.message
    await remove_inline(bot, message)
    await return_to_start(message, bot, state)  # Вызов основной функции
    await bot.answer_callback_query(callback_query.id)

@form_router.callback_query(lambda c: c.data == 'Заново заполнить приём пищи inline new')
async def inline_button_handler(callback_query: CallbackQuery, state: FSMContext, bot: Bot) -> None:
    print('new inline')
    message = callback_query.message
    await remove_inline(bot, message)
    await get_eating_again_choice(message, state, bot)
    await bot.answer_callback_query(callback_query.id)

@form_router.callback_query(lambda c: c.data == 'Заново заполнить приём пищи inline edit')
async def inline_button_handler(callback_query: CallbackQuery, state: FSMContext, bot: Bot) -> None:
    print('edit inline')
    message = callback_query.message
    await remove_inline(bot, message)
    await get_edit_eating_again_choice(message, state, bot)
    await bot.answer_callback_query(callback_query.id)
@form_router.callback_query(lambda c: c.data == 'Закончить inline')
async def inline_button_handler(callback_query: CallbackQuery, state: FSMContext, bot: Bot) -> None:
    print('ЗАКОНЧИЛ')
    message = callback_query.message
    await remove_inline(bot, message)
    user_id = message.chat.id
    await get_eating_end_changing_choice(message, state, bot, user_id=user_id)
    await bot.answer_callback_query(callback_query.id)

async def stop_bot(bot: Bot):
    await bot.send_message(settings.bots.admin_id, text='Бот остановлен')




async def start():
    global pool
    pool_ = await create_pool()
    pool = pool_
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - %(name)s - '
                               '%(message)s')
    bot = Bot(token=settings.bots.bot_token)
    dp = Dispatcher()
    dp.include_router(form_router)

    await Tortoise.init(
        db_url='mysql://root:lqsMY@localhost:3306/bot_bjym',
        modules={'models': ['real_core.database.models']},
    )
    await Tortoise.generate_schemas()


    # dp.shutdown.register(stop_bot)
    # dp.message.register(get_films, F.text == 'Какие фильмы вообще есть?')
    # dp.message.register(get_start)
    try:
        # await print_restart_all(bot, 'Бот перезапущен')
        await asyncio.gather(timer_to_subscription_verification(), timer_until_notification(bot), dp.start_polling(bot))
    finally:
        await bot.session.close()


if __name__ == '__main__':
    asyncio.run(start())
