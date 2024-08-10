from real_core.database.to_user import get_all_bjym_from_db_tort, get_one_bjym_from_db_tort
from real_core.data_processing.bjym_edit_from_user import get_local_date
from var import temporary_data
from aiogram import Bot
from aiogram.types import Message, CallbackQuery
from real_core.keyboards.var import previous_inline
async def get_all_bjym_to_user(user_id, date):
    eatings = await get_all_bjym_from_db_tort(user_id, date)
    text_to_user_mas = []
    total_k = 0
    total_mass_of_b_j_y = [0, 0, 0]
    for eat in eatings:
        ind = eat.num_in_day
        print(ind,'     ', eat.bjym)
        text_last, k_last, rows, mass_of_b_j_y = await convert_bjym_from_db_to_user(eat.bjym)
        total_mass_of_b_j_y[0] += mass_of_b_j_y[0]
        total_mass_of_b_j_y[1] += mass_of_b_j_y[1]
        total_mass_of_b_j_y[2] += mass_of_b_j_y[2]
        total_k += k_last
        num = str(ind)
        text_add = 'Приём пищи ' + num + ':' + text_last + '\n'
        # if rows > 1:
        #     text_add_kkal = 'В этом приёме пищи: ' + str(k_last) + ' ккал\n\n'
        # else:
        #     text_add_kkal = '\n'
        text_add_kkal = '<u>Итог: ' + str(k_last) + ' ккал\n\n</u>'
        text_to_user_mas.append(text_add + text_add_kkal)

    total_k = round(total_k, 1)
    if total_k % 1 == 0:
        total_k = int(total_k)
    total_b, total_j, total_y = await convert_total_bjy_from_int_to_str(total_mass_of_b_j_y)
    text_add = '\n<u>ИТОГ ЗА ДЕНЬ:</u>\n' + \
               'Белки:          ' + total_b + ' г\n' +\
               'Жиры:          ' + total_j + ' г\n' +\
               'Углеводы:   ' + total_y + ' г\n' +\
               'Ккал:            ' + str(total_k)
    text_to_user_mas.append(text_add)
    text_to_user = ''.join(text_to_user_mas)
    print(text_to_user)
    return text_to_user

async def get_one_bjym_to_user(user_id, date, num_in_day=1):
    eating_num_in_day = await get_one_bjym_from_db_tort(user_id, date, num_in_day)
    eating_num_in_day = eating_num_in_day.bjym
    text_last, k_last, rows, mass_of_b_j_y = await convert_bjym_from_db_to_user(eating_num_in_day)
    text_add = text_last
    # if rows > 1:
    #     text_add_kkal = '\n\nВ этом приёме пищи: ' + str(k_last) + ' ккал'
    # else:
    #     text_add_kkal = ''
    text_add_kkal = '\n\n<u>Итог: ' + str(k_last) + ' ккал</u>'
    text_to_user = text_add + text_add_kkal
    print(text_to_user)
    return text_to_user


async def get_one_bjym_to_user_realtime(bjym_realtime):
    eating_num_in_day = bjym_realtime.rstrip()
    text_last, k_last, rows, mass_of_b_j_y = await convert_bjym_from_db_to_user(eating_num_in_day)
    text_add = text_last
    # if rows > 1:
    #     text_add_kkal = '\n\nВ этом приёме пищи: ' + str(k_last) + ' ккал'
    # else:
    #     text_add_kkal = ''
    text_add_kkal = '\n\n<u>Итог: ' + str(k_last) + ' ккал</u>'
    text_to_user = text_add + text_add_kkal
    print(text_to_user)
    return text_to_user

async def convert_bjym_from_db_to_user(bjym: str):
    rows = 0
    positions = bjym.split('\n')
    text = ''
    kkal = 0
    mass_of_b_j_y = [0, 0, 0]
    for pos in positions:
        rows += 1
        bjymkn = pos.split()
        b = bjymkn[0]
        j = bjymkn[1]
        y = bjymkn[2]
        m = bjymkn[3]
        k = bjymkn[4]
        name = ' '.join(bjymkn[5:])
        if name != '':
            name += ' '
        text += '\n' + b + ' ' + j + ' ' + y + ' \u200B' + m + ' ' + name + '(' + k + ' ккал)'
        kkal += float(k)
        mass_of_b_j_y[0] += (float(b) * float(m) / 100)
        mass_of_b_j_y[1] += (float(j) * float(m) / 100)
        mass_of_b_j_y[2] += (float(y) * float(m) / 100)
    text = text.replace(" ", "\u00A0")
    kkal = round(kkal, 1)
    if kkal % 1 == 0:
        kkal = int(kkal)
    return text, kkal, rows, mass_of_b_j_y


async def convert_total_bjy_from_int_to_str(total_mass_of_b_j_y):
    bjy = []
    for elem in total_mass_of_b_j_y:
        elem = round(elem, 1)
        if elem % 1 == 0:
            bjy.append(str(int(elem)))
        else:
            bjy.append(str(elem))
    return bjy

async def delete_last_messages(chat_id, user_id, bot):
    global temporary_data
    if 'last_mes' in temporary_data[user_id]:
        print('need del:',temporary_data[user_id]['last_mes'])
        for mes_id in temporary_data[user_id]['last_mes']:
            await bot.delete_message(chat_id, mes_id)  ###
        del temporary_data[user_id]['last_mes']

async def add_to_delete_later(user_id, sent_message):
    global temporary_data
    if 'last_mes' not in temporary_data[user_id]:
        temporary_data[user_id]['last_mes'] = []
    temporary_data[user_id]['last_mes'].extend(sent_message)


async def remove_inline(bot: Bot, message: Message):
    global previous_inline
    user_id = message.chat.id
    if user_id in previous_inline:
        inline_id = previous_inline[user_id]
        del previous_inline[user_id]
        await bot.edit_message_reply_markup(chat_id=user_id,
                                            message_id=inline_id,
                                            reply_markup=None)

