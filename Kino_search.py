import pymysql
import asyncio
from datetime import datetime
import requests


def main():
    def transform_date_to_en(day, month, year):
        return f'{year}.{month}.{day}'

    def transform_date_to_ru(ymd):
        ymd = str(ymd)
        return f'{ymd[8:]}.{ymd[5:7]}.{ymd[:4]}'


    class Cinema_SEC():
        def serch_info_films_parent(self, d_1, d_2, dd_1, dd_2, dm_1, dm_2, dy_1, dy_2, delimiter, de_1, de_2):
            for url_d in self.url_dates:
                db_date = url_d[d_1:d_2]
                db_date = transform_date_to_en(db_date[dd_1:dd_2], db_date[dm_1:dm_2], db_date[dy_1:dy_2])
                print(db_date)
                print(url_d)
                if self.id == 1:      #'Columbus'
                    text_page = requests.get(url_d).text
                    text_page_name = text_page.split(delimiter)[de_1:de_2]
                elif self.id == 2:    #'Europeyskiy'
                    text_page = requests.get(url_d, headers=self.headers).text
                    text_page_name = text_page.split(delimiter)[de_1:de_2]
                elif self.id == 3:   #'Mari'
                    text_page = requests.get(url_d).text
                    text_page_name = text_page.split('"adds"')
                    if len(text_page_name) > 1:
                        text_page_name = text_page_name[1]
                    else:
                        continue
                    text_page_name = text_page_name.split(delimiter)[de_1:de_2]
                len_st = len(self.serch_time)
                if (self.id == 1) or (self.id == 2):
                    len_sc = len(self.serch_cost)
                elif self.id == 3:
                    len_sc = min(len(self.serch_cost_kreslo), len(self.serch_cost_divan))
                for tpn in text_page_name:
                    times = 0
                    for el in tpn:
                        if el == '"' or el == '(':
                            break
                        else:
                            times += 1
                    db_name_film = tpn[:times:].rstrip()
                    db_name_film = db_name_film.replace('-', '—')
                    print(db_name_film)  # название фильма

                    res_t = 0
                    st = 0
                    res_find = []
                    while res_t != -1:
                        res_t = tpn.find(self.serch_time, st)
                        if res_t == -1:
                            break
                        if self.id == 1:
                            st, vrem = self.unique(res_t, len_st, len_sc, self.serch_cost, tpn).copy()
                        elif self.id == 2:
                            st, vrem = self.unique(res_t, len_st, len_sc, tpn, self.serch_cost)  # .copy()
                        elif self.id == 3:
                            st, vrem = self.unique(res_t, len_st, self.serch_cost_divan, self.serch_cost_kreslo,tpn)  # .copy()
                        res_find.append(vrem)
                    for t in res_find:
                        print(tpn[t[0]:t[1]], tpn[t[2]:t[3]], end='\n')  # время и цена
                        database.filter_and_insert_data(self.sec, db_name_film, db_date, t, tpn)
                    print()
                    print('\n\n')


    class Columbus(Cinema_SEC):
        def __init__(self, url, sec, name_cin, addr):
            self.url = url
            # self.serch_time = '"v69CDo-9TnnL2QVdJPMpqw==">'   /устарело
            # self.serch_cost = '"y0gUE2sdwIMyWc990NQPSA==">'
            self.serch_time = 'r_gzS2BkVe5yHxcYwfkK">'
            self.serch_cost = '"J52YROaNVTJ8YnB4LPeK">'
            self.id = 1
            self.sec = sec
            self.name_cin = name_cin
            self.addr = addr
            self.serch_dates_url()
            self.serch_info_films()

        def serch_dates_url(self): #результат: url на каждый доступный день
            url = self.url
            res = requests.get(url)
            dates = res.text.split('"dates":[')[1]
            vrem = ','
            offset = 1
            url_add = []
            while vrem == ',':
                vrem = dates[offset + 11]
                url_add.append(dates[offset:offset + 10:])
                offset += 13
            full_url_dates = []
            for i in url_add:
                full_url_dates.append(url + i)
            self.url_dates = full_url_dates
            # for i in self.url_dates:
            #     print(i)

        def serch_info_films(self): #результат: название, дата и время 2023-12-22
            database.new_cinema(self.sec, self.addr, self.name_cin)
            self.serch_info_films_parent(-10, None, 8, 10, 5, 7, None, 4, 'alt="', 1, -1)


        def unique(self,res_t, len_st, len_sc, serch_cost, tpn):
            st = res_t + len_st
            res_c = tpn.find(serch_cost, st)
            end = res_c + len_sc
            while tpn[end] != '<':
                end += 1
            return [st, [res_t + len_st, res_t + len_st + 5, res_c + len_sc, end]]

    class Europeyskiy(Cinema_SEC):
        def __init__(self, url, sec, name_cin, addr):
            self.url = url
            self.serch_time = '"shedule_session_time">'
            self.serch_cost = '"shedule_session_price">'
            self.id = 2
            self.headers = {
                    # 'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
                    # 'accept-encoding': 'gzip, deflate, br',
                    'accept-language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
                    'cache-control': 'max-age=0',
                    'cookie': 'ab=b; _ym_uid=1702802202886304052; _ym_d=1702802202; _gcl_au=1.1.142919661.1702802203; k_show_mob_adv=1; tmr_lvid=e5863b7ba9e18ba93c687bddde0be738; tmr_lvidTS=1702802204369; adtech_uid=e85fa816-6e94-48f9-877d-a421252b9298%3Akinoteatr.ru; top100_id=t1.4481163.1322836934.1702802205013; city_code=moscow; PHPSESSID=622dmk053pgqs077kb6qqtnj5h; k_timeId=169384904; _ym_isad=1; _ym_visorc=b; _gid=GA1.2.172336593.1702916227; cf_clearance=MxxBwKFmsl03Xg5.rs6.bsp1p_JwVN0NceAXnFolPRo-1702917287-0-1-417e8044.1409e36f.167fdfa4-0.2.1702917287; _ga_HBT98E0YZP=GS1.1.1702916213.2.1.1702917291.60.0.0; _ga=GA1.2.875648457.1702802204; last_visit=1702910094069%3A%3A1702917294069; tmr_detect=1%7C1702917294553; cto_bundle=eRkrp19Fcnc3Smt6aVQ4aDZrb2QwOTIzQTZPdERpdkJ0UDZaREtZNUVuTDBxNFJjZHlQWkRyTmFPSmNJT25NQWJJUFU0Y2o3TE1LaEdFOVhmJTJCJTJCa3hhcCUyQnhZVDZ4RmJKWSUyQlNXdDlnM1JyVDMyM3I1R0x6QmNvdzFrWTBPQmclMkZNQnFVVGlsUGwlMkZBakZ0WCUyRjE2OUVkekNOeDJadyUzRCUzRA; skip_browser_geo=1; t3_sid_4481163=s1.1263482300.1702916250149.1702917681926.3.11; t3_sid_6613496=s1.52727528.1702916252402.1702917681932.3.11',
                    # 'if-modified-since': 'Mon, 18 Dec 2023 16:55:54 GMT',
                    'sec-ch-ua': '"Not_A Brand";v="99", "Google Chrome";v="109", "Chromium";v="109"',
                    'sec-ch-ua-mobile': '?0',
                    'sec-ch-ua-platform': '"Windows"',
                    'sec-fetch-dest': 'document',
                    'sec-fetch-mode': 'navigate',
                    'sec-fetch-site': 'none',
                    'sec-fetch-user': '?1',
                    'upgrade-insecure-requests': '1',
                    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
                }
            self.sec = sec
            self.name_cin = name_cin
            self.addr = addr
            self.serch_dates_url()
            self.serch_info_films()

        def serch_dates_url(self):  # результат: url на каждый доступный день
            url = self.url
            headers = {
                # 'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
                # 'accept-encoding': 'gzip, deflate, br',
                'accept-language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
                'cache-control': 'max-age=0',
                'cookie': 'ab=b; _ym_uid=1702802202886304052; _ym_d=1702802202; _gcl_au=1.1.142919661.1702802203; k_show_mob_adv=1; tmr_lvid=e5863b7ba9e18ba93c687bddde0be738; tmr_lvidTS=1702802204369; adtech_uid=e85fa816-6e94-48f9-877d-a421252b9298%3Akinoteatr.ru; top100_id=t1.4481163.1322836934.1702802205013; city_code=moscow; PHPSESSID=622dmk053pgqs077kb6qqtnj5h; k_timeId=169384904; _ym_isad=1; _ym_visorc=b; _gid=GA1.2.172336593.1702916227; cf_clearance=MxxBwKFmsl03Xg5.rs6.bsp1p_JwVN0NceAXnFolPRo-1702917287-0-1-417e8044.1409e36f.167fdfa4-0.2.1702917287; _ga_HBT98E0YZP=GS1.1.1702916213.2.1.1702917291.60.0.0; _ga=GA1.2.875648457.1702802204; last_visit=1702910094069%3A%3A1702917294069; tmr_detect=1%7C1702917294553; cto_bundle=eRkrp19Fcnc3Smt6aVQ4aDZrb2QwOTIzQTZPdERpdkJ0UDZaREtZNUVuTDBxNFJjZHlQWkRyTmFPSmNJT25NQWJJUFU0Y2o3TE1LaEdFOVhmJTJCJTJCa3hhcCUyQnhZVDZ4RmJKWSUyQlNXdDlnM1JyVDMyM3I1R0x6QmNvdzFrWTBPQmclMkZNQnFVVGlsUGwlMkZBakZ0WCUyRjE2OUVkekNOeDJadyUzRCUzRA; skip_browser_geo=1; t3_sid_4481163=s1.1263482300.1702916250149.1702917681926.3.11; t3_sid_6613496=s1.52727528.1702916252402.1702917681932.3.11',
                # 'if-modified-since': 'Mon, 18 Dec 2023 16:55:54 GMT',
                'sec-ch-ua': '"Not_A Brand";v="99", "Google Chrome";v="109", "Chromium";v="109"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
                'sec-fetch-dest': 'document',
                'sec-fetch-mode': 'navigate',
                'sec-fetch-site': 'none',
                'sec-fetch-user': '?1',
                'upgrade-insecure-requests': '1',
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
            }
            res = requests.get(url, headers=headers)
            # print(res)
            dates = res.text.split('data-dates="')[1]
            # print(url)
            # print(res.text)
            vrem = ','
            offset = 0
            url_add = []
            while vrem == ',':
                vrem = dates[offset + 10]
                url_add.append(f'?date={dates[offset:offset + 10:]}')
                offset += 11
            full_url_dates = []
            for i in url_add:
                full_url_dates.append(url + i)
            self.url_dates = full_url_dates
            # for i in self.url_dates:
            #     print(i)

        def serch_info_films(self): #результат: название, дата и время 2023-12-22
            database.new_cinema(self.sec, self.addr, self.name_cin)
            self.serch_info_films_parent(-10, None, 8, 10, 5, 7, None, 4, 'data-gtm-ga4-list-item-name="', 1, None)


        def unique(self, res_t, len_st, len_sc, tpn, serch_cost):
            start_1 = res_t + len_st
            while tpn[start_1] == ' ':
                start_1 += 1
            end_1 = start_1 + 5
            st = end_1
            res_c = tpn.find(serch_cost, st)
            start_2 = res_c + len_sc
            end_2 = res_c + len_sc
            add_start = True
            while tpn[end_2] != '.':
                end_2 += 1
                if add_start:
                    start_2 += 1
                if tpn[start_2] != ' ':
                    add_start = False
            return [st, [start_1, end_1, start_2, end_2]]

    class Mari(Cinema_SEC):
        def __init__(self, url, sec, name_cin, addr):
            self.url = url
            self.serch_time = '<div class="time">'
            self.serch_cost_kreslo = '<img src="/i/armchair/svg.svg" alt="">'
            self.serch_cost_divan = '<img src="/i/pic_lie.svg" alt="">'
            self.id = 3
            self.sec = sec
            self.name_cin = name_cin
            self.addr = addr
            self.serch_dates_url()
            self.serch_info_films()

        def serch_dates_url(self):  # результат: url на каждый доступный день
            url = self.url
            res = requests.get(url) # + 'cinema/18/')
            dates = res.text.split(' <a href="/msk/schedule/')[1:]
            url_add = []
            for i in dates:
                url_add.append(i[:10])
            full_url_dates = []
            for i in url_add:
                full_url_dates.append(f'{url}{i}/')
            self.url_dates = full_url_dates
            # for i in self.url_dates:
            #     print(i)

        def serch_info_films(self): #результат: название, дата и время 2023-12-22
            database.new_cinema(self.sec, self.addr, self.name_cin)
            self.serch_info_films_parent(-11, -1, 0, 2, 3, 5, 6, None, '.jpg" alt="', 1, None)


        def unique(self, res_t, len_st, serch_cost_divan, serch_cost_kreslo, tpn):
            st = res_t + len_st
            res_c_1 = tpn.find(serch_cost_divan, st)
            res_c_2 = tpn.find(serch_cost_kreslo, st)
            res_c = max(res_c_1, res_c_2)
            st = res_c
            end = tpn.find('₽', st)
            start = end
            while tpn[start] != ' ':
                start -= 1
            start += 1
            return [st, [res_t + len_st, res_t + len_st + 5, start, end + 1]]

    #Atlantis сайт говно гавна
    class Atlantis():
        def __init__(self, url):
            self.url = url

        def serch_dates_url(self,): #результат: url на каждый доступный день
            url = self.url
            res = requests.get(url + 'preset=today')
            dates = res.text.split('{"props":{"dates":[')[1]
            vrem = ','
            offset = 1
            url_add = []
            while vrem == ',':
                vrem = dates[offset + 11]
                url_add.append(dates[offset:offset + 10:])
                offset += 13
            full_url_dates = []
            for i in url_add:
                full_url_dates.append(url + 'date=' + i)
            self.url_dates = full_url_dates
            for i in self.url_dates:
                print(i)

        def serch_info_films(self,): #результат: название, дата и время
            for url_d in  self.url_dates:
                print(url_d[-10:])
                text_page = requests.get(url_d).text
                # text_have_cost = text_page.split('event_has_tickets&quot;:')[1:]
                text_page_name = text_page.split('aria-label="')[7:-1]
                # text_page_name = text_page_name[1: len(text_page_name) - 1]

                for tpn in text_page_name:
                    times = 0
                    for el in tpn:
                        if el == '"' or el == '(':
                            break
                        else:
                            times += 1
                    print(tpn[:times:])  # название фильма

                    text_have_cost = tpn.split('event_has_tickets&quot;:')[1:]
                    bool_have_cost = None
                    if text_have_cost[0][0] == 't':  # true
                        serch_time = '"button2__text">'
                        serch_cost = '"atooltip__content">'
                        bool_have_cost = True
                    elif text_have_cost[0][0] == 'f':  # false
                        serch_time = '"schedule-sessions__item"'
                        serch_cost = ''
                        bool_have_cost = False
                    else:
                        raise BaseException('ошибка определения возможности покупки билета')
                    len_st = len(serch_time)
                    len_sc = len(serch_cost)

                    res_t = 0
                    st = 0
                    res_find = []
                    while res_t != -1:
                        print(12345)
                        res_t = tpn.find(serch_time, st)
                        if res_t == -1:
                            break
                        if bool_have_cost == True:
                            st = res_t + len_st
                            res_c = tpn.find(serch_cost, st)
                            end = res_c + len_sc
                            while tpn[end] != '<':
                                end += 1
                        elif bool_have_cost == False:
                            res_c = 0
                            len_sc = 0
                            end = 0
                        res_find.append([res_t + len_st, res_t + len_st + 5, res_c + len_sc, end, bool_have_cost])
                    for t in res_find:
                        if t[4] == True: #bool_have_cost
                            print(tpn[t[0]:t[1]], tpn[t[2]:t[3]], end='\n')  # время и цена
                        elif t[4] == False:
                            print(tpn[t[0]:t[1]], 'X', end='\n')  # время
                    print()
                print('\n\n')
                # break

    class DataDase():
        def __init__(self, name_db, name_tables):
            self.name_db = name_db
            self.cinema_id = 0
            self.name_tables = name_tables.copy()   #['cinema', 'film', 'seance']
            # Подключение к MySQL
            connection = pymysql.connect(
                host='localhost',  # Адрес MySQL-сервера
                user='root',  # Имя пользователя MySQL
                password='lqsMY',  # Пароль пользователя MySQL
                charset='utf8mb4',  # Кодировка
                cursorclass=pymysql.cursors.DictCursor
            )
            try:
                with connection.cursor() as cursor:
                    create_db_query = f"DROP DATABASE {self.name_db}"
                    cursor.execute(create_db_query)
                    # Создание новой базы данных
                    create_db_query = f"CREATE DATABASE IF NOT EXISTS {self.name_db}"
                    cursor.execute(create_db_query)
            finally:
                connection.close()

        def create_tables(self):
            # Очистка таблицы перед вставкой новых данных
            connection = pymysql.connect(
                host='localhost',  # Адрес MySQL-сервера
                user='root',  # Имя пользователя MySQL
                password='lqsMY',  # Пароль пользователя MySQL
                charset='utf8mb4',  # Кодировка
                cursorclass=pymysql.cursors.DictCursor
            )
            try:
                with connection.cursor() as cursor:
                    # Переключение на базу данных "my_database"
                    use_db_query = f"USE {self.name_db}"
                    cursor.execute(use_db_query)

                    # truncate_table_query = f"TRUNCATE TABLE {name_sec}"
                    # cursor.execute(truncate_table_query)

                    # Создание таблицы Cinema
                    create_table_query = f'''
                                CREATE TABLE IF NOT EXISTS {self.name_tables[0]} (
                                    id INT NOT NULL UNIQUE,
                                    name VARCHAR(32) NOT NULL,
                                    name_cin VARCHAR(32) NOT NULL,
                                    addr VARCHAR(128) NOT NULL
                                )
                            '''
                    cursor.execute(create_table_query)
                    # Создание таблицы film
                    create_table_query = f'''
                                CREATE TABLE IF NOT EXISTS {self.name_tables[1]} (
                                    id INT AUTO_INCREMENT PRIMARY KEY,
                                    name_film VARCHAR(96) NOT NULL,
                                    cost INT NOT NULL,
                                    const_ BOOL NOT NULL,
                                    cinema_id INT NOT NULL,
                                    FOREIGN KEY (cinema_id) REFERENCES cinema(id)
                                )
                            '''
                    cursor.execute(create_table_query)
                    # Создание таблицы seance
                    create_table_query = f'''
                                CREATE TABLE IF NOT EXISTS {self.name_tables[2]} (
                                    id INT AUTO_INCREMENT PRIMARY KEY,
                                    date DATE NOT NULL,
                                    time VARCHAR(5) NOT NULL
                                )
                            '''
                                    # film_id INT NOT NULL
                                    # FOREIGN KEY (film_id) REFERENCES film(id)
                    cursor.execute(create_table_query)
            finally:
                connection.close()

        def new_cinema(self, name, addr, name_cin):# Очистка таблицы перед вставкой новых данных
            connection = pymysql.connect(
                host='localhost',  # Адрес MySQL-сервера
                user='root',  # Имя пользователя MySQL
                password='lqsMY',  # Пароль пользователя MySQL
                charset='utf8mb4',  # Кодировка
                cursorclass=pymysql.cursors.DictCursor
            )
            self.cinema_id += 1
            try:
                with connection.cursor() as cursor:
                    # Переключение на базу данных "my_database"
                    use_db_query = f"USE {self.name_db}"
                    cursor.execute(use_db_query)

                    # Вставка данных
                    insert_query = f"INSERT INTO {self.name_tables[0]} (id, name, name_cin, addr) VALUES (%s, %s, %s, %s)"
                    values = (self.cinema_id, name, name_cin, addr)
                    cursor.execute(insert_query, values)
                    connection.commit()
            finally:
                connection.close()

        def insert_data(self, name_film, cost, const_, date, time):
            # Очистка таблицы перед вставкой новых данных
            connection = pymysql.connect(
                host='localhost',  # Адрес MySQL-сервера
                user='root',  # Имя пользователя MySQL
                password='lqsMY',  # Пароль пользователя MySQL
                charset='utf8mb4',  # Кодировка
                cursorclass=pymysql.cursors.DictCursor
            )
            try:
                with connection.cursor() as cursor:
                    # Переключение на базу данных "my_database"
                    use_db_query = f"USE {self.name_db}"
                    cursor.execute(use_db_query)

                    # Вставка данных
                    insert_query = f"INSERT INTO {self.name_tables[1]} (cinema_id, name_film, cost, const_) VALUES (%s, %s, %s, %s)"
                    values = (self.cinema_id, name_film, cost, const_)
                    cursor.execute(insert_query, values)

                    # Вставка данных
                    insert_query = f"INSERT INTO {self.name_tables[2]} (date, time) VALUES (%s, %s)"
                    values = (date, time)
                    cursor.execute(insert_query, values)

                    connection.commit()
            finally:
                connection.close()

        def filter_and_insert_data(self, sec_, db_name_film, db_date, t, tpn):
            # print(db_date)
            # print(tpn[t[0]:t[1]], tpn[t[2]:t[3]], end='\n')  # время и цена
            db_time = tpn[t[0]:t[1]]
            db_cost = tpn[t[2]:t[3]]
            bool_const = db_cost[0].isdecimal()
            db_cost = "".join(c for c in db_cost if c.isdecimal())
            # database.insert_data(sec_, db_name_film, db_date, db_time, db_cost, bool_const)
            database.insert_data(db_name_film, db_cost, bool_const, db_date, db_time)


    #Атлантис,                             сайт говно говна
    # url = 'https://afisha.yandex.ru/moscow/cinema/places/atlantis-kino?place-schedule-'
    # atlantis = Atlantis(url)
    # atlantis.serch_dates_url()
    # atlantis.serch_info_films()
    # https://afisha.yandex.ru/moscow/cinema/places/atlantis-kino?place-schedule-preset=today
    # https://afisha.yandex.ru/moscow/cinema/places/atlantis-kino?place-schedule-date=2023-12-20


    tables = ['cinema', 'film', 'seance']
    database = DataDase('my_database', tables)
    database.create_tables()

    info_about_cinemas = [
        [
            "https://kinomax.ru/prazhskaya/",
            'Columbus',
            'Киномакс',
            'М. Пражская'
        ],
        [
            'https://kinoteatr.ru/raspisanie-kinoteatrov/evropa/',
            'Europeyskiy',
            'Синема парк',
            'М. Киевская'
        ],
        [
            'https://www.mirage.ru/msk/schedule/',
            'Mari',
            'Мираж синема',
            'М. Марьино'
        ]
    ]
    if True:# == False:
        info_bool = [True, True, True]
        # info_bool = [False, False, False]
        if len(info_bool) != len(info_about_cinemas):
            raise BaseException('Входные данные разной длинны')
        urls = []
        for i in range(len(info_about_cinemas)):
            if info_bool[i]:
                urls.append(info_about_cinemas[i][0])
        print(urls)
        for i in info_about_cinemas:
            print(i)


        current_time = datetime.now()
        if info_bool[0]:
            columbus = Columbus(*info_about_cinemas[0])

        if info_bool[1]:
            europeyskiy = Europeyskiy(*info_about_cinemas[1])

        if info_bool[2]:
            mari = Mari(*info_about_cinemas[2])

        delta_time = datetime.now() - current_time
        print(delta_time)


main()