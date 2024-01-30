from aiogram import Bot, Dispatcher, F, Router
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import asyncio
import logging
from core.handlers.basic import get_start, start_menu, get_film_from_film, get_date_from_film, get_res_from_film, get_res_from_unique, get_update, get_sec_from_sec, get_date_from_sec, get_res_from_sec, get_info_bot
from core.settings import settings

state_text = ['Обновить данные о сеансах',
              'Какие фильмы вообще есть?',
              'Конкретный фильм',
              'Конкретный ТЦ',
              'О боте']


form_router = Router()


class Form(StatesGroup):
    start = State()
    film_choice_name = State()
    film_choice_date = State()
    sec_choice = State()
    sec_choice_name = State()
    sec_choice_date = State()

@form_router.message(CommandStart())
async def command_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_start(message)

# @form_router.message(Command(state_text[5]))
@form_router.message(F.text == 'Вернуться в начало')
async def return_to_start(message: Message, bot:Bot, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await start_menu(message)


@form_router.message(Form.start, F.text == state_text[0])
async def get_update_and_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_update(message)


@form_router.message(Form.start, F.text == state_text[1])
async def get_res_from_unique_and_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_res_from_unique(message)


@form_router.message(Form.start, F.text == state_text[2])
async def get_film_choice_name(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.film_choice_name)
    await get_film_from_film(message)

@form_router.message(Form.film_choice_name)
async def get_film_choice_date(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.film_choice_date)
    await get_date_from_film(message)

@form_router.message(Form.film_choice_date)
async def get_res_from_film_and_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_res_from_film(message)


@form_router.message(Form.start, F.text == state_text[3])
async def get_sec_choice_name(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.sec_choice_name)
    await get_sec_from_sec(message)

@form_router.message(Form.sec_choice_name)
async def get_sec_choice_date(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.sec_choice_date)
    await get_date_from_sec(message)

@form_router.message(Form.sec_choice_date)
async def get_res_from_film_and_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_res_from_sec(message)


@form_router.message(Form.start, F.text == state_text[4])
async def get_info_bot_and_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.start)
    await get_info_bot(message)


async def stop_bot(bot: Bot):
    await bot.send_message(settings.bots.admin_id, text='Бот остановлен')



async def start():
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - [(levelname)s] - %(name)s - '
                               '(%(filename)s).%(funcName)s(%(lineno)d) - %(message)s')
    bot = Bot(token = settings.bots.bot_token)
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