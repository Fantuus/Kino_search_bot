import re
from list_of_products import find_comands_in_products

async def determine_data_from_user(text: str):
    words = text.split()
    if len(words) >= 4:
        bjum = []
        name = ''
        for ind, val in enumerate(words[:4]):
            words[ind] = val.replace(',', '.')
        check_or_bjym = await is_correct_bju_all(words[:3])
        if check_or_bjym == False:
            return False
        else:
            bjum.extend(check_or_bjym)
        if await is_correct_m(words[3]):
            bjum.append(float(words[3]))
        else:
            return False
        if len(words) > 4:
            for word in words[4:]:
                name += word + ' '
        name = name.rstrip()
    else:
        return False
    cal = await bjum_to_calories(*bjum)
    for ind, val in enumerate(bjum):
        if val % 1 == 0:
            bjum[ind] = int(val)
    bjymk = [*bjum, cal, name]
    bjymk_str = ''
    for el in bjymk:
        bjymk_str += str(el) + ' '
    bjymk_str = bjymk_str.rstrip()
    return bjymk_str


async def is_correct_bju_all(bjy: list):
    bjum = []
    for i in bjy:
        if await is_correct_bju(i):
            bjum.append(float(i))
        else:
            return False
    if (sum(list(map(float, bjy))) > 100) or sum(list(map(float, bjy))) <= 0:
        return False
    return bjum


async def bjum_to_calories(b,j,y,m):
    cal = 0
    cal += 4.1 * b
    cal += 9.1 * j
    cal += 4.1 * y
    cal = cal / 100 * m
    cal = round(cal, 1)
    if cal % 1 == 0:
        cal = int(cal)
    return cal

async def is_correct_bju(a):
    res = True
    try:
        if isinstance(float(a), float):
            a = float(a)
            if not (0 <= a <= 100):
                res = False
    except ValueError:
        res = False
    return res

async def is_correct_m(a):
    res = True
    try:
        isinstance(float(a), float)
        if float(a) <= 0:
            res = False
    except ValueError:
        res = False
    return res




async def is_valid_command(command):
    pattern = r'^[a-zA-Z0-9/_]+$'
    return bool(re.match(pattern, command))

async def determine_data_for_my_products(text: str):
    words = text.split()
    len_words = len(words)
    if len_words >= 5:
        len_name = len_words - 4
        name = ' '.join(words[:len_name])

        bjy = []
        for ind in range(len_name, len_name+3):
            bjy.append(words[ind])
        for ind, val in enumerate(bjy):
            bjy[ind] = val.replace(',', '.')
        bjy = await is_correct_bju_all(bjy.copy())
        if bjy == False:
            return False

        command = words[-1]
        if ((command[0] == '/') and (command.count('/') == 1) and (await is_valid_command(command))) == False:
            return False
    else:
        return False

    for ind, val in enumerate(bjy):
        if val % 1 == 0:
            bjy[ind] = int(val)
    bjy = f'{bjy[0]} {bjy[1]} {bjy[2]}'
    name_bjy_command = f'{name} {bjy} {command}'
    return name_bjy_command


async def check_is_new_product(product_dictionary_my: str, new_product_command: str, new_product_name: str):
    product_commands_my = await find_comands_in_products(product_dictionary_my)
    for prod_com in product_commands_my:
        if prod_com == new_product_command:
            return 'old_command'
    product_dictionary_my = product_dictionary_my.split('\n')
    for product in product_dictionary_my:
        product = product.split()
        prod_name = ' '.join(product[:-4])
        if prod_name == new_product_name:
            return 'old_name'
    return 'new'
