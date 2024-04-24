async def determine_data_from_user(text:str):
    is_good = True
    words = text.split()
    if len(words) >= 4:
        bjum = []
        name = ''
        for i in words[:3]:
            if await is_correct_bju(i):
                bjum.append(float(i))
            else:
                is_good = False
        if sum(list(map(int, words[:3]))) > 100:
            is_good = False
        if await is_correct_m(words[3]):
            bjum.append(float(words[3]))
        else:
            is_good = False
        if len(words) > 4:
            for word in words[4:]:
                name += word + ' '
        name = name.rstrip()
    else:
        is_good = False
    if is_good:
        cal = await bjum_to_calories(*bjum)
        for ind, val in enumerate(bjum):
            if val % 1 == 0:
                bjum[ind] = int(val)
        bjymk = [*bjum, cal, name]
        bjymk_str = ''
        for el in bjymk:
            bjymk_str += str(el) + ' '
        bjymk_str = bjymk_str.rstrip()
        # print('бжум:', *bjum)
        # print('калории:', cal)
        # print('название:', name)
        # print()
        return bjymk_str
    else:
        # print('again')
        # print()
        return False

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
                res= False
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




# determine_data_from_user('10 20 50 200 помидор нах')
# determine_data_from_user('110 20 50 200 ебейшая кола')
# determine_data_from_user('-10 20 50 200 спелое яйцо')
# determine_data_from_user('10 20 50 200 живое молоко')
# determine_data_from_user('10 20 50 200 какищ')
# determine_data_from_user('10 20.0 50.5 200')
# determine_data_from_user('10 20 50 0')
