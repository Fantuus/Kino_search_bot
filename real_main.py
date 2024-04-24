pool = None
temporary_data = {}


from aiogram import Bot, Dispatcher, F, Router
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import asyncio
import logging
import datetime
from real_core.handlers.basic import get_start, start_menu, get_eating_today, get_new_eating, get_edit_eating, \
    get_calendar, get_day_of_calendar, get_search, get_info_bot, get_eating_end_changing, get_eating_again, \
    get_eating_new_product, get_edit_eating_new_product, get_edit_eating_again, get_edit_eating_end_changing, \
    get_edit_eating_new_product_add, get_eating_again_add, get_edit_eating_again_add, \
    get_day_of_calendar_cannot_change, get_day_of_calendar_can_change, get_calendar_select_eating_for_change, \
    get_days_of_calendar_cannot_change
from real_core.settings import settings
from real_core.database.create_pool import create_pool
from real_core.database.convert_data import count_num_in_day, get_bjym_from_db


from real_core.data_processing.dates_calendar import get_dates_in_month, transform_date_to_en
state_text = ['Приём пищи',
              'Календарь',
              'Поиск',
              'Инструкция']

form_router = Router()


class Form(StatesGroup):
    start = State()
    eating_today = State()

    new_eating = State()
    new_eating_again = State()

    edit_eating = State()
    # edit_eating_again = State()

    calendar = State()
    calendar_selected_month = State()
    calendar_select_eating = State()
    day_of_calendar = State()


@form_router.message(CommandStart())
async def command_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_start(message)


@form_router.message(F.text == 'Вернуться в начало')
async def return_to_start(message: Message, bot: Bot, state: FSMContext) -> None:
    global temporary_data
    await state.set_state(Form.start)
    user_id = message.from_user.id
    if user_id in temporary_data:
        del temporary_data[user_id]
    await start_menu(message)


@form_router.message(Form.start, F.text == state_text[0])  #Приём пищи
async def get_eating_today_choice_new_or_edit(message: Message, state: FSMContext) -> None:
    global temporary_data
    # print(temporary_data)
    user_id = message.from_user.id
    date = datetime.date.today()
    # print(date, user_id)
    print(type(pool), type(user_id), type(date))
    print(await count_num_in_day(pool, user_id, date))
    print(await count_num_in_day(pool, user_id, date))
    print(await count_num_in_day(pool, user_id, date))
    num_in_day = await count_num_in_day(pool, user_id, date) #тут 0
    print(await count_num_in_day(pool, user_id, date))
    # print('в таблице будет num_in_day:', num_in_day)
    print(temporary_data)
    temporary_data[user_id] = {'date': date, 'num_in_day': num_in_day, 'bjym': ''}
    print(temporary_data)
    print(await count_num_in_day(pool, user_id, date))
    await state.set_state(Form.eating_today)
    print(await count_num_in_day(pool, user_id, date))
    await get_eating_today(message, num_in_day)

@form_router.message(Form.eating_today, F.text == 'Добавить приём пищи')
async def get_new_eating_choice(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.from_user.id
    date = datetime.date.today()
    num_in_day = await count_num_in_day(pool, user_id, date) + 1
    temporary_data[user_id] = {'date': date, 'num_in_day':num_in_day, 'bjym': ''}
    await state.set_state(Form.new_eating)
    await get_new_eating(message, user_id, temporary_data[user_id])

@form_router.message(Form.new_eating, F.text == 'Закончить')
async def get_eating_end_changing_choice(message: Message, state: FSMContext) -> None:
    user_id = message.from_user.id
    await state.set_state(Form.start)
    await get_eating_end_changing(message, pool, user_id, temporary_data[user_id])


@form_router.message(Form.new_eating, F.text == 'Заново')
async def get_eating_again_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.new_eating)
    await get_new_eating_choice(message, state)


@form_router.message(Form.new_eating) #текст с БЖУ
async def get_eating_new_product_choice(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.from_user.id
    await state.set_state(Form.new_eating)
    ret = await get_eating_new_product(message, pool, user_id, temporary_data[user_id])
    if ret != None:
        temporary_data[user_id] = ret




@form_router.message(Form.eating_today)#, F.text == '1 приём пищи')   #text == 1-5 приём пищи
async def get_edit_eating_choice(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.from_user.id
    date = datetime.date.today()
    num_in_day = message.text.split()[0]
    temporary_data[user_id] = {'date': date, 'num_in_day': num_in_day, 'bjym': ''}
    print('выбран приём пищи:',num_in_day)
    await state.set_state(Form.edit_eating)
    await get_edit_eating(message)


@form_router.message(Form.edit_eating, F.text == 'Добавить продукт в этот приём пищи')
async def get_edit_eating_new_product_choice(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.from_user.id
    bjym = await get_bjym_from_db(pool, user_id, temporary_data[user_id])
    temporary_data[user_id]['bjym'] = bjym
    await state.set_state(Form.edit_eating)
    await get_edit_eating_new_product(message)

@form_router.message(Form.edit_eating, F.text == 'Закончить')################3
async def get_edit_eating_end_changing_choice(message: Message, state: FSMContext) -> None:
    print('Этот код никогда не выполняется 1')
    await state.set_state(Form.start)
    await get_edit_eating_end_changing(message)

@form_router.message(Form.edit_eating, F.text == 'Заново заполнить приём пищи')  #'Добавить приём пищи'
async def get_edit_eating_again_choice(message: Message, state: FSMContext) -> None:
    user_id = message.from_user.id
    await state.set_state(Form.new_eating)
    await get_new_eating(message, user_id, temporary_data[user_id])


@form_router.message(Form.edit_eating) #текст с БЖУ
async def get_edit_eating_new_product_add_choice(message: Message, state: FSMContext) -> None:
    global temporary_data
    user_id = message.from_user.id
    await state.set_state(Form.new_eating)
    ret = await get_eating_new_product(message, pool, user_id, temporary_data[user_id])
    if ret != None:
        temporary_data[user_id] = ret
    # await state.set_state(Form.edit_eating)
    # await get_edit_eating_new_product_add(message)


@form_router.message(Form.start, F.text == state_text[1])  #Календарь
async def get_calendar_choice_day(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.calendar)
    await get_calendar(message, pool)

@form_router.message(Form.calendar, F.text[:7] == 'Сегодня')
async def get_today_of_calendar_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.day_of_calendar)
    global temporary_data
    user_id = message.from_user.id
    date = transform_date_to_en(message.text[8:])
    temporary_data[user_id] = {'date': date}
    print(temporary_data)
    await get_day_of_calendar_can_change(message)

@form_router.message(Form.calendar, F.text[:5] == 'Вчера')
async def get_yesterday_of_calendar_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.day_of_calendar)
    global temporary_data
    user_id = message.from_user.id
    date = transform_date_to_en(message.text[6:])
    temporary_data[user_id] = {'date': date}
    print(temporary_data)
    await get_day_of_calendar_can_change(message)

@form_router.message(Form.day_of_calendar, F.text == 'Показать что я ел')
async def get_day_of_calendar_cannot_change_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_day_of_calendar_cannot_change(message)

@form_router.message(Form.day_of_calendar, F.text == 'Редактировать')
async def get_edit_eating_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.calendar_select_eating)
    await get_eating_today_choice_new_or_edit(message, state)
    # await get_calendar_select_eating_for_change(message)

@form_router.message(Form.calendar_select_eating)  #выбор приёма пищи для редактирования
async def get_edit_eating_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.edit_eating)
    await get_edit_eating(message)

@form_router.message(Form.calendar) # месяц год      Апрель 2024
async def get_days_of_calendar_cannot_change_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.calendar_selected_month)
    user_id = message.from_user.id
    dates = await get_dates_in_month(pool, user_id, message.text)
    await get_days_of_calendar_cannot_change(message, dates)

@form_router.message(Form.calendar_selected_month) # выбор конкретной даты
async def get_day_of_calendar_cannot_change_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    user_id = message.from_user.id
    await get_day_of_calendar_cannot_change(message)


@form_router.message(Form.start, F.text == state_text[2])
async def get_search_choice(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_search(message)


@form_router.message(Form.start, F.text == state_text[3])
async def get_info_bot_and_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_info_bot(message)




async def stop_bot(bot: Bot):
    await bot.send_message(settings.bots.admin_id, text='Бот остановлен')




async def start():
    global pool
    pool_ = await create_pool()
    pool = pool_
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - [(levelname)s] - %(name)s - '
                               '(%(filename)s).%(funcName)s(%(lineno)d) - %(message)s')
    bot = Bot(token=settings.bots.bot_token)
    dp = Dispatcher()
    dp.include_router(form_router)
    # dp.shutdown.register(stop_bot)
    # dp.message.register(get_films, F.text == 'Какие фильмы вообще есть?')
    # dp.message.register(get_start)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == '__main__':
    asyncio.run(start())