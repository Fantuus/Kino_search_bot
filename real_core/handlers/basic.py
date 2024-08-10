from aiogram import types, Bot
from aiogram.types import Message, FSInputFile
# from Kino_search import main
from real_core.data_processing.bjym_new_from_user import new_bjym_temp, new_bjym_to_db
# import Kino_search
from real_core.keyboards.reply import keyboard_start, keyboard_restart, keyboard_eating_today_func, keyboard_new_eating_func, \
    keyboard_edit_eating_func, keyboard_calendar_func, keyboard_day_of_calendar_func, \
    keyboard_calendar_days_in_month, \
    keyboard_get_time_zone, keyboard_get_time_delta, keyboard_new_eating_inline, \
    keyboard_new_eating_edit_inline, keyboard_notification, keyboard_about_payments, \
    keyboard_pay, keyboard_my_products, keyboard_my_products_empty, keyboard_my_products_del
# from print_from_db import Print_res
import datetime
from real_core.data_processing.dates_calendar import get_dates_all, group_dates_and_month, transform_date_to_ru
from real_core.database.new_user import set_new_time_zone, set_new_time_delta, get_time_zone_delta, \
    set_new_time_offset, set_new_date_subscription, get_date_subscribe_until, add_num_of_subscribes, \
    set_status_subscription, get_status_subscription, set_new_time_notification, get_time_notification, \
    set_new_time_offset_notification
from real_core.data_processing.bjym_edit_from_user import get_local_date

from real_core.data_processing.print_to_user import get_all_bjym_to_user, get_one_bjym_to_user, get_one_bjym_to_user_realtime
from real_core.Instruction.text import start_text, instruction_text
from aiogram.exceptions import TelegramBadRequest
from var import video_file_id
from var import temporary_data
from real_core.keyboards.var import previous_inline
from real_core.database.for_pay.payments import generate_ind_id_for_user
from pay.robokassa import generate_payment_link
from real_core.database.add_new_bjym import delete_eating_from_table
from real_core.database.products import get_my_products_from_db, update_my_products_from_db
from real_core.data_processing.check_correct_from_user import determine_data_for_my_products, check_is_new_product, is_correct_m
from list_of_products import product_basic, product_basic_commands, find_comands_in_products
previous_messages = {}




async def get_start(message: Message):
    await message.answer(f'Приветствую, <b>{message.from_user.first_name}</b>!\n'
                         f'{start_text}', parse_mode="html", reply_markup=keyboard_start)

async def get_start_from_unknown(message: Message):
    await message.answer(f'Если пользоваться кнопками - всё будет хорошо', reply_markup=keyboard_start)


async def start_menu(message: Message):
    await message.answer(f'Главное меню доступно', reply_markup=keyboard_start)

async def get_is_limit_num_in_day(message: Message):#, bot: Bot):
    sent_message = await message.answer(f'Добавлено слишком много приёмов пищи в этот день. \nВы можете дополнить предыдущие приёмы пищи', reply_markup=keyboard_start)
    return [sent_message.message_id]
async def get_eating_today(message: Message, nums_in_day):#, bot: Bot):
    sent_message = await message.answer(f'Выберите действие', reply_markup=await keyboard_eating_today_func(nums_in_day))
    return [sent_message.message_id]

async def get_new_eating(message: Message, user_id, temp_data_user_id, bot: Bot):
    global previous_messages
    global previous_inline
    date = temp_data_user_id['date']
    num_in_day = temp_data_user_id['num_in_day']
    previous_messages[user_id] = {'date': date, 'num_in_day': num_in_day, 'bjym': ''}
    # await message.answer(f'Введите Б Ж У М (название) \n*Это добавление продукта в только что созданном приёме пищи*', reply_markup=await keyboard_new_eating_func())
    inline_id = await message.answer(f'Введите Б Ж У М (название)', reply_markup=await keyboard_new_eating_inline())
    previous_inline[user_id] = inline_id.message_id
async def get_new_eating_edit(message: Message, user_id, temp_data_user_id, bot: Bot):
    global previous_messages
    global previous_inline
    date = temp_data_user_id['date']
    num_in_day = temp_data_user_id['num_in_day']
    previous_messages[user_id] = {'date': date, 'num_in_day': num_in_day, 'bjym': ''}
    # await message.answer(f'Введите Б Ж У М (название) \n*Это добавление продукта в только что созданном приёме пищи*', reply_markup=await keyboard_new_eating_func())
    inline_id = await message.answer(f'Введите Б Ж У М (название)', reply_markup=await keyboard_new_eating_edit_inline())
    previous_inline[user_id] = inline_id.message_id

async def get_delete_eating_edit(message: Message, user_id, temp_data_user_id):
    date = temp_data_user_id['date']
    num_in_day = temp_data_user_id['num_in_day']
    await delete_eating_from_table(user_id, date, num_in_day)
    await message.answer(f'Приём пищи удалён', reply_markup=keyboard_start)


async def get_eating_end_changing(message: Message, user_id, temp_data_user_id):#, bot: Bot):
    print('Заношу в базу')
    date = temp_data_user_id['date']
    num_in_day = int(temp_data_user_id['num_in_day'])
    bjym = temp_data_user_id['bjym'].rstrip()
    if bjym != '':
        await new_bjym_to_db(user_id, date, num_in_day, bjym)
        text_to_user = await get_one_bjym_to_user_realtime(bjym)
        await message.answer(f'Данные сохранены \n{text_to_user}', parse_mode="html", reply_markup=keyboard_start)
    else: #удаление строки из базы через замену на пустой приём пищи
        await message.answer(f'Приём пищи не изменён', reply_markup=keyboard_start)

async def get_eating_end_changing_empty(message: Message):#, bot: Bot):
    await message.answer(f'Приём пищи не добавлен', reply_markup=keyboard_start)


async def get_massa_for_eating_new_product(message: Message, user_id):###############################
    global temporary_data
    massa = message.text.replace(',', '.')
    sent_message_user = message
    if await is_correct_m(massa) == False:
        if 'last_mes' in temporary_data[user_id]:
            if len(temporary_data[user_id]['last_mes']) == 1:
                temporary_data[user_id]['very_last_mes'] = temporary_data[user_id]['last_mes']
                del temporary_data[user_id]['last_mes']
        sent_message_bot = await message.answer(f'Некорректный ввод')#, reply_markup=keyboard_restart)
        return [sent_message_user.message_id, sent_message_bot.message_id], '', 'again'
    else:
        name = temporary_data[user_id]['need_massa']['name']
        bjy = temporary_data[user_id]['need_massa']['bjy']
        bjym = f'{bjy} {massa} {name}'
        return [], bjym, 'end'




async def get_eating_new_product(message: Message, user_id, temp_data_user_id, bjym = ''):#, bot: Bot):
    global temporary_data
    global previous_inline
    if bjym == '':
        message_text = message.text
    else:
        message_text = bjym
    print('Пользователь ввёл:', message_text)
    if len(temp_data_user_id['bjym']) + len(message_text) < 1900:
        temp_data_user_id = await new_bjym_temp(message_text, temp_data_user_id, user_id)
        if temp_data_user_id == False:
            sent_message_bot = await message.answer('Некорректный ввод', parse_mode="html", reply_markup=await keyboard_new_eating_inline())
            previous_inline[user_id] = sent_message_bot.message_id
            sent_message_user = message
            if 'last_mes' in temporary_data[user_id]:
                if len(temporary_data[user_id]['last_mes']) == 1:
                    temporary_data[user_id]['very_last_mes'] = temporary_data[user_id]['last_mes']
                    del temporary_data[user_id]['last_mes']
            return [sent_message_user.message_id, sent_message_bot.message_id]
        else:
            if ('last_mes' in temporary_data[user_id]) and ('very_last_mes' in temporary_data[user_id]):
                temporary_data[user_id]['last_mes'].extend(temporary_data[user_id]['very_last_mes'])
                del temporary_data[user_id]['very_last_mes']
            # await message.answer(f'Добавлен продукт Б Ж У М (название) \n*Это добавление продукта в только что созданном приёме пищи*', reply_markup=keyboard_new_eating_func())
            text_to_user = await get_one_bjym_to_user_realtime(temp_data_user_id['bjym'])
            sent_message = await message.answer(text_to_user, parse_mode="html", reply_markup=await keyboard_new_eating_inline())
            previous_inline[user_id] = sent_message.message_id
            return [sent_message.message_id]
    else:  #не влезет в базу
        sent_message_bot = await message.answer('Новый ингредиент не влезает', parse_mode="html", reply_markup=await keyboard_new_eating_inline())
        previous_inline[user_id] = sent_message_bot.message_id
        sent_message_user = message
        if 'last_mes' in temporary_data[user_id]:
            if len(temporary_data[user_id]['last_mes']) == 1:
                temporary_data[user_id]['very_last_mes'] = temporary_data[user_id]['last_mes']
                del temporary_data[user_id]['last_mes']
        return [sent_message_user.message_id, sent_message_bot.message_id]

async def get_edit_eating(message: Message, user_id, date, num_in_day):#, bot: Bot):
    text_to_user = await get_one_bjym_to_user(user_id, date, num_in_day)
    await message.answer(text_to_user, parse_mode="html", reply_markup=await keyboard_edit_eating_func())
    # await message.answer(f'Вы выбрали приём пищи Х. В него уже входит: \nКартошка без пюрешки Б Ж У М', reply_markup=keyboard_edit_eating_func())

async def get_edit_eating_new_product(message: Message):#, bot: Bot):
    global previous_inline
    inline_id = await message.answer(f'Введите Б Ж У М (название)', reply_markup=await keyboard_new_eating_edit_inline())
    previous_inline[message.chat.id] = inline_id.message_id



async def get_calendar(message: Message):
    user_id = message.chat.id
    dates = await group_dates_and_month(user_id)
    sent_message = await message.answer(f'Выберите интересующий день', reply_markup=await keyboard_calendar_func(dates))
    return [sent_message.message_id]

async def get_day_of_calendar_can_change(message: Message, user_id, date):#, bot: Bot):
    text_to_user = await get_all_bjym_to_user(user_id, date)
    await message.answer(text_to_user, parse_mode="html", reply_markup=await keyboard_day_of_calendar_func())
    # await message.answer(f'Выбран день Сегодня/Вчера. Что будем с ним делать?', reply_markup=keyboard_day_of_calendar_func())

async def get_day_of_calendar_cannot_change(message: Message, user_id, date):
    text_to_user = await get_all_bjym_to_user(user_id, date)
    await message.answer(text_to_user, parse_mode="html", reply_markup=keyboard_start)

    # await message.answer(f'Вот что вы ели в тот день: \nЧёрная смородина \nТыква \nИ ещё оооочень много инфы за весь день', reply_markup=keyboard_start)


async def get_days_of_calendar_cannot_change(message: Message, dates):#, bot: Bot):
    sent_message = await message.answer(f'Выберите день этого месяца', reply_markup=await keyboard_calendar_days_in_month(dates))
    return [sent_message.message_id]





async def get_search(message: Message):#, bot: Bot):
    await message.answer(f'{product_basic}', reply_markup=keyboard_start)


async def get_info_bot(message: Message, bot: Bot):
    global video_file_id
    file_path = "real_core/Instruction/Video_instruction.mp4"
    print('файл с видеоинструкцией')
    try:
        await message.answer(f'{instruction_text}', parse_mode="html", reply_markup=keyboard_start)
        sending_video = await message.answer(f'Видео-инструкция вот вот появится...')
        if video_file_id == None:
            print('отправляется новым файлом, первый раз после запуска бота')
            sent_message = await message.answer_video(video=types.FSInputFile(path=file_path,),)
        else:
            sent_message = await message.answer_video(video=video_file_id)
            print('отправляется по id_file, быстро')
        video_file_id = sent_message.video.file_id
        await bot.delete_message(message.chat.id, sending_video.message_id)###
    except TelegramBadRequest:
        sent_message = await message.answer_video(video=types.FSInputFile(path=file_path, ), )
        video_file_id = sent_message.video.file_id
        print('Старый id_file устарел, был создан новый')
        await bot.delete_message(message.chat.id, sending_video.message_id)  ###


async def get_time_zone(message: Message):
    await message.answer(f'Укажите ваш часовой пояс. \nНапример у Москвы он равен +3 UTC', reply_markup=await keyboard_get_time_zone())

async def get_time_delta(message: Message):
    user_id = message.chat.id
    new_time_zone = message.text
    try:
        int(new_time_zone)
        await set_new_time_zone(user_id, new_time_zone)
    except ValueError:
        print('Некорректный time_zone')
    await message.answer(f'Укажите время обновления дня', reply_markup=await keyboard_get_time_delta())

async def get_time_end(message: Message):
    user_id = message.chat.id
    new_time_delta = message.text.split(':')[0]
    print(new_time_delta)
    try:
        new_time_delta = int(new_time_delta)
        await set_new_time_delta(user_id, new_time_delta)
    except ValueError:
        print('Некорректный time_delta')
    time_zone, time_delta = await get_time_zone_delta(user_id)

    try:
        new_time_offset = int(time_zone) - int(time_delta)
        if new_time_offset < 0:
            new_time_offset += 24
        elif new_time_offset >= 24:
            new_time_offset -= 24
        await set_new_time_offset(user_id, new_time_offset)

        #обновление time_offset_notification_utc
        time_zone, time_notification = await get_time_notification(user_id)
        try:
            new_time_offset_notification_utc = int(time_notification) - int(time_zone)
            if new_time_offset_notification_utc < 0:
                new_time_offset_notification_utc += 24
            elif new_time_offset_notification_utc >= 24:
                new_time_offset_notification_utc -= 24
            await set_new_time_offset_notification(user_id, new_time_offset_notification_utc)
        except ValueError:
            print('Некорректный new_time_offset_notification_utc')
    except ValueError:
        print('Некорректный new_time_offset')

    await message.answer(f'Часовой пояс: {time_zone} UTC '
                         f'\nВремя обновления: {time_delta}:00', reply_markup=keyboard_start)


async def choice_notification(message: Message):
    await message.answer(f'Во сколько присылать уведомления с итогом калорий за день?', reply_markup=await keyboard_notification())

async def set_notification(message: Message):
    user_id = message.chat.id
    text = message.text
    if text == 'Не присылать уведомления':
        new_status = 0
        new_time_notification = 23
        await set_new_time_notification(user_id, new_time_notification, new_status)
        await message.answer(f'Ежедневные уведомления отключены', reply_markup=keyboard_start)

    else:
        new_time_notification = message.text.split(':')[0]
        print(new_time_notification)
        try:
            new_time_notification = int(new_time_notification)
            new_status = 1
            await set_new_time_notification(user_id, new_time_notification, new_status)
        except ValueError:
            print('Некорректный new_time_notification')
        time_zone, time_notification = await get_time_notification(user_id)
        try:
            new_time_offset_notification_utc = int(time_notification) - int(time_zone)
            if new_time_offset_notification_utc < 0:
                new_time_offset_notification_utc += 24
            elif new_time_offset_notification_utc >= 24:
                new_time_offset_notification_utc -= 24

            await set_new_time_offset_notification(user_id, new_time_offset_notification_utc)
        except ValueError:
            print('Некорректный new_time_offset_notification_utc')
        await message.answer(f'Ежедневные уведомления будут приходить в {time_notification}:00', reply_markup=keyboard_start)


async def get_subscription_about(message: Message):
    user_id = message.chat.id
    status_old = await get_status_subscription(user_id)
    if status_old == 0:
        text = 'Подписка не активна\n'
    elif status_old == 1:
        date_old = await get_date_subscribe_until(user_id)
        date_old_ru = await transform_date_to_ru(date_old)
        text = f'Подписка будет активна до {date_old_ru} включительно\n'
    await message.answer(f'{text}Продление подписки стоит Х рублей на 30 дней', reply_markup=await keyboard_about_payments())

async def get_subscription_pay(message: Message, cost=299):
    user_id = message.chat.id
    ind_id = await generate_ind_id_for_user(user_id)
    link_for_pay = generate_payment_link('jackeehardbot', 'R35psqJVyFkaL323EPYC', cost, ind_id, 'Подписка на бота на 30 дней')

    print(link_for_pay)
    await message.answer(f'Если возникли проблемы: @пишимне', reply_markup=await keyboard_pay(link_for_pay))


async def get_all_products_without_same(message: Message, user_id):
    global temporary_data
    my_products = await get_my_products_from_db(user_id)
    remainder_basic_products, product_all_commands = await get_basic_products_without_same_my__and_set_all_prod(my_products)
    await message.answer(f'{remainder_basic_products}\n\n{my_products}')

    names_products_basic, name_to_bjy_basic, command_to_bjy_and_name_basic = await get_products_names__and_name_to_bjy(remainder_basic_products)
    names_products_my, name_to_bjy_my, command_to_bjy_and_name_my = await get_products_names__and_name_to_bjy(my_products)

    names_products = names_products_basic | names_products_my
    name_to_bjy = {**name_to_bjy_basic, **name_to_bjy_my}
    command_to_bjy_and_name = {**command_to_bjy_and_name_basic, **command_to_bjy_and_name_my}
    temporary_data[user_id]['products'] = {'names_products': names_products, 'name_to_bjy': name_to_bjy, 'command_to_bjy_and_name': command_to_bjy_and_name, 'commands': product_all_commands}

async def get_products_names__and_name_to_bjy(products: str):
    products = products.split('\n')
    names_products = set()
    name_to_bjy = {}
    command_to_bjy_and_name = {}
    for product in products:
        if product != '':
            product = product.split()
            name = ' '.join(product[:-4])
            bjy = ' '.join(product[-4:-1])
            command = product[-1]

            names_products.add(name)
            name_to_bjy.update({name: bjy})
            command_to_bjy_and_name.update({command: {'bjy': bjy, 'name': name}})
    return names_products, name_to_bjy, command_to_bjy_and_name


async def get_basic_products_without_same_my__and_set_all_prod(my_products):
    product_my_commands = await find_comands_in_products(my_products)
    basic_products_same_my = product_basic_commands & product_my_commands
    product_all_commands = product_basic_commands | product_my_commands
    if len(basic_products_same_my) == 0:
        return product_basic, product_all_commands
    else:
        remainder_basic_products = product_basic.split('\n')
        need_del_product_id = []
        for ind, product in enumerate(remainder_basic_products):
            prod_command = product.split()[-1]
            if prod_command in basic_products_same_my:
                need_del_product_id.append(ind)
        for i in need_del_product_id[::-1]:
            del remainder_basic_products[i]
        remainder_basic_products = '\n'.join(remainder_basic_products)
        return remainder_basic_products, product_all_commands



async def get_my_products(message: Message, user_id):
    my_products = await get_my_products_from_db(user_id)
    if (my_products == None) or (my_products == ''):
        await message.answer(f'Список ваших продуктов пока пуст', reply_markup=await keyboard_my_products_empty())
    else:
        await message.answer(f'Список ваших продуктов:\n\n' + my_products, reply_markup=await keyboard_my_products())


async def my_products_add_before(message: Message):
    await message.answer(f'Пример:\n\nРис 10 20 30 /xyis\n\nПосле / используйте английские буквы, цифры или _', reply_markup=keyboard_restart)

async def my_products_add(message: Message, user_id):
    global temporary_data
    text = message.text
    name_bjy_command = await determine_data_for_my_products(text)
    sent_message_user = message
    if name_bjy_command == False:
        if 'last_mes' in temporary_data[user_id]:
            if len(temporary_data[user_id]['last_mes']) == 1:
                temporary_data[user_id]['very_last_mes'] = temporary_data[user_id]['last_mes']
                del temporary_data[user_id]['last_mes']
        sent_message_bot = await message.answer(f'Некорректный ввод')#, reply_markup=keyboard_restart)
        return [sent_message_user.message_id, sent_message_bot.message_id], 'again'

    else:
        product_dictionary_my = await get_my_products_from_db(user_id)
        name_bjy_command_words = name_bjy_command.split()
        new_product_command = name_bjy_command_words[-1]
        new_product_name = ' '.join(name_bjy_command_words[:-4])
        if new_product_name[0] != '/':
            is_new = await check_is_new_product(product_dictionary_my, new_product_command, new_product_name)
            print('is_new =', is_new)
            if is_new == 'new':
                if product_dictionary_my == None:
                    product_dictionary_my = ''
                product_dictionary_my = f'{product_dictionary_my}\n{name_bjy_command}'.lstrip()

                await update_my_products_from_db(user_id, product_dictionary_my)
                await message.answer(f'Обновлённый список ваших продуктов:\n\n{product_dictionary_my}', reply_markup=await keyboard_my_products())
                return [], 'end'
            elif is_new == 'old_command':
                sent_message_bot = await message.answer(f'У вас уже есть продукт с {new_product_command}', reply_markup=keyboard_restart)
                return [sent_message_user.message_id, sent_message_bot.message_id], 'again'
            elif is_new == 'old_name':
                sent_message_bot = await message.answer(f'У вас уже есть продукт с названием {new_product_name}', reply_markup=keyboard_restart)
                return [sent_message_user.message_id, sent_message_bot.message_id], 'again'
        else:
            sent_message_bot = await message.answer(f'Название продукта не должно начинаться с "/"', reply_markup=keyboard_restart)
            return [sent_message_user.message_id, sent_message_bot.message_id], 'again'

async def my_products_del_before(message: Message, user_id):
    my_products = await get_my_products_from_db(user_id)
    await message.answer(f'Выберите продукт для удаления', reply_markup=await keyboard_my_products_del(my_products))

async def my_products_del(message: Message, user_id):
    global temporary_data
    product_for_del = message.text
    my_products = await get_my_products_from_db(user_id)
    my_products = my_products.split('\n')
    for ind, val in enumerate(my_products):
        if val == product_for_del:
            del my_products[ind]
            break
    my_products = '\n'.join(my_products)
    await update_my_products_from_db(user_id, my_products)
    sent_message_bot = await message.answer(f'Продукт удалён', reply_markup=await keyboard_my_products_del(my_products))
    return [sent_message_bot.message_id]

async def need_subscribe(message: Message):
    await message.answer(f'Ваша подписка истекла. Для подробной информации нажмите на /subscription')
