import pymysql
# import asyncio
import random

cinema_to_id = {'Columbus':1, 'Europeyskiy':2, 'Mari':3}
def transform_date_to_ru(ymd):
    ymd = str(ymd)
    return f'{ymd[8:]}.{ymd[5:7]}.{ymd[:4]}'

def transform_date_to_en(dmy):
    return f'{dmy[6:]}-{dmy[3:5]}-{dmy[:2]}'

class DB():
    def __init__(self, name_db):
        self.name_db = name_db

database = DB('my_database')
class Print_res():
    @staticmethod
    def print_unique():
        res = ''
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)
        select_query = f"SELECT name_film, cost, name, date, time FROM film JOIN seance ON film.id=seance.id JOIN cinema ON film.cinema_id=cinema.id WHERE (name_film, cost) IN (SELECT name_film, MIN(cost) FROM film GROUP BY name_film) ORDER BY name_film, date, time, name ASC"
        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            arrow_old = {"name_film": ""}
            count = 1 # сколько дешёвых сеансов одного фильма
            for arrow in result:
                if arrow["name_film"] != arrow_old["name_film"]:
                    count = 1
                    # print(f'\n{arrow["name_film"]}   {arrow["cost"]} ₽')
                    res += f'\n<i>{arrow["name_film"]}</i>   {arrow["cost"]} ₽\n'
                # print(f'{arrow["name"]}  { transform_date_to_ru(arrow["date"])}  {arrow["time"]} ')


                if count <= 3: # не более 3 записей
                    res += f'{arrow["name"]}  { transform_date_to_ru(arrow["date"])}  {arrow["time"]}\n'
                    count += 1
                arrow_old = arrow

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()
        return res

    @staticmethod
    def print_unique_film_for_film():
        res = []
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)
        select_query = f"SELECT name_film FROM film GROUP BY name_film ORDER BY name_film ASC"
        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            for row in result:
                # print(row['name_film'])
                res.append(row['name_film'])

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()
        return res

    @staticmethod
    def print_film(film, date):
        res = ''
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)

        if date == 'Все даты':
            select_query = f"SELECT name_film, cost, name, date, time, const_ FROM film JOIN seance ON film.id=seance.id JOIN cinema ON film.cinema_id=cinema.id WHERE name_film = '{film}' ORDER BY date, name, time ASC"
        else:
            date = transform_date_to_en(date)
            select_query = f"SELECT name_film, cost, name, date, time, const_ FROM film JOIN seance ON film.id=seance.id JOIN cinema ON film.cinema_id=cinema.id WHERE name_film = '{film}' AND date='{date}' ORDER BY name, time ASC"

        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            arrow_old = {"date": "", "name": ""}
            for arrow in result:
                if arrow["date"] != arrow_old["date"]:
                    print(f'\n{ transform_date_to_ru(arrow["date"])}  {arrow["name_film"]}')
                    res += f'\n<b>{ transform_date_to_ru(arrow["date"])}     {arrow["name_film"]}</b>\n'
                    arrow_old = {"date": "", "name": ""}
                if arrow["name"] != arrow_old["name"]:
                    print(f'{arrow["name"]}')
                    res += f'<i>{arrow["name"]}</i>\n'
                if arrow["const_"] == 1:
                    add = '     '
                else:
                    add = ' от'
                print(f'{arrow["time"]} {add} {arrow["cost"]} ₽')
                res += f'{arrow["time"]} {add} {arrow["cost"]} ₽\n'
                arrow_old = arrow

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()
        return res

    @staticmethod
    def print_unique_sec_for_sec():
        res = []
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)
        select_query = f"SELECT name FROM cinema GROUP BY name ORDER BY name ASC"
        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            for row in result:
                # print(row['name'])
                res.append(row['name'])

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()
        return res


    @staticmethod
    def print_sec(cinema, date):
        date = transform_date_to_en(date)
        res = ''
        cinema_id = cinema_to_id[cinema]
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)

        select_query = f"SELECT name, name_film, cost, const_, name, date, time FROM film JOIN seance ON film.id=seance.id JOIN cinema ON film.cinema_id=cinema.id WHERE seance.date = '{date}' AND cinema.id = {cinema_id} ORDER BY name_film, time ASC"
        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            print(result[0]["name"],  transform_date_to_ru(result[0]["date"]), end='')
            res += f'<b>{result[0]["name"]}     {transform_date_to_ru(result[0]["date"])}</b>\n'
            arrow_old = {"name_film": ""}
            for arrow in result:
                if arrow["name_film"] != arrow_old["name_film"]:
                    print(f'\n{arrow["name_film"]}')
                    res += f'\n<i>{arrow["name_film"]}</i>\n'
                if arrow["const_"] == 1:
                    add = '     '
                else:
                    add = ' от'
                print(f'{arrow["time"]} {add} {arrow["cost"]} ₽')
                res += f'{arrow["time"]} {add} {arrow["cost"]} ₽\n'
                arrow_old = arrow

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()
        return res

    @staticmethod
    def possible_date_for_film(name_film):
        res = []
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)
        select_query = f"SELECT name_film, date FROM film JOIN seance ON film.id=seance.id WHERE name_film = '{name_film}' GROUP BY date ORDER BY date ASC"
        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            for row in result:
                print(transform_date_to_ru(row['date']))
                res.append(transform_date_to_ru(row['date']))
        return res

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()


    @staticmethod
    def possible_date_for_sec(cinema):
        res = []
        cinema_id = cinema_to_id[cinema]
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)
        select_query = f"SELECT name, date FROM film JOIN seance ON film.id=seance.id JOIN cinema ON film.cinema_id=cinema.id WHERE cinema.id = '{cinema_id}' GROUP BY date ORDER BY date ASC"
        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            for row in result:
                print(transform_date_to_ru(row['date']))
                res.append(transform_date_to_ru(row['date']))

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()
        return res

    @staticmethod
    def info():
        res = ''
        connection = pymysql.connect(
            host='localhost',  # Адрес MySQL-сервера
            user='root',  # Имя пользователя MySQL
            password='lqsMY',  # Пароль пользователя MySQL
            charset='utf8mb4',  # Кодировка
            cursorclass=pymysql.cursors.DictCursor
        )
        use_database_query = f"USE {database.name_db}"
        with connection.cursor() as cursor:
            cursor.execute(use_database_query)
        select_query = f"SELECT name, name_cin, addr FROM cinema ORDER BY name ASC"
        with connection.cursor() as cursor:
            cursor.execute(select_query)
            result = cursor.fetchall()
            for row in result:
                # print(f'ТЦ {row["name"]}, {row["name_cin"]} \nАдрес: {row["addr"]}\n')
                res += f'\nТЦ <i>{row["name"]}</i>, {row["name_cin"]} \nАдрес: {row["addr"]}\n'

        # Выполнение коммита, чтобы сохранить изменения
        connection.commit()
        connection.close()
        return res

    @staticmethod
    def need_wait():
        text = {
            0: f'Пока можно сделать подход на отжимания',
            1: f'А ты чистил зубы сегодня?',
            2: f'Время для мандаринок?',
            3: f'Тикток справится и без тебя, можно заняться чем-то полезным',
            4: f'Есть предложение "Пугало пугало". Где тут существительное, а где глагол?',
            5: f'Если устал - закрой глаза и отдохни',
            6: f'Минутка развития. На сербсом Дед Мороз будет "Деда Мраз"',
            7: f'Помогите детям найти их пап. Помидор. Карнишон. Мандарин. Огурец. Лимон. Черри. Апельсин. Помело',
            8: f'Даты правления династии Романовых:\n'
               f'Михаил Федорович (1613 – 1645)\n'
               f'Алексей Михайлович «Тишайший» (1645 – 1676)\n'
               f'Федор III Алексеевич (1676 – 1682)\n'
               f'Иван V (1682 – 1696)\n'
               f'Петр I «Великий» (1682 – 1725)\n'
               f'Екатерина I (1725 – 1727)\n'
               f'Петр II (1727 – 1730)\n'
               f'Анна Иоанновна (1730 – 1740)\n'
               f'Иван VI Антонович (1740 – 1741)\n'
               f'Елизавета Петровна (1741 – 1761)\n'
               f'Петр III Федорович(1761 – 1762)\n'
               f'Екатерина II «Великая» (1762 – 1796)\n'
               f'Павел I (1796 – 1801)\n'
               f'Александр I (1801 – 1825)\n'
               f'Николай I (1825 – 1855)\n'
               f'Александр II (1855 – 1881)\n'
               f'Александр III (1881 – 1894)\n'
               f'Николай II (1894 – 1917)',
            9: f'Давно делал растяжку?',
            10: f'Если сложно подождать пол минуты, можешь сам искать информацию по всем сайтам интернета',
            11: f'Завтрак - это то, что ты ел сегодня утром. Сегодник - это то, что ты будешь есть завтра утром',
            12: f'Как поживает твоё пузико? Как арбуз или тетрать по математике?',
            13: f'Хоть февраль и меньше других месяцев, но его морозы сильнее',
            14: f'Успеешь придумать 10 слов на букву "ф"?',
            15: f'Придумайте сюда ещё смешные надписи, я устал'
        }
        ind = random.randint(0, len(text)-1)
        # print(text[ind])
        return text[ind]

Print_res.need_wait()

#запрос 1 типа
# print(Print_res.print_unique())


#запрос 2 типа
# film = 'TheatreHD: Валькирия'
# date = '2024-01-01'
# date = 0 #все даты
# Print_res.possible_date_for_film(film)
# Print_res.print_film(film, date)


#запрос 3 типа
# cinema_to_id = {'Columbus':1, 'Europeyskiy':2, 'Mari':3}
# date = '2024-01-07'
# cinema_name = 'Columbus'
# Print_res.possible_date_for_sec(cinema_name)
# Print_res.print_sec(cinema_name, date)

# Print_res.print_unique_film_for_film()
