import imaplib
import email
from email.header import decode_header
import time
from real_core.database.for_pay.payments import set_success_true

from real_core.settings import settings
from aiogram import Bot
from pay.correcting_subscription import renew_subscription
import asyncio
from tortoise import Tortoise

def connect_to_mail(username, password):
    # Подключаемся к серверу
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(username, password)
    return mail

async def check_new_mail(mail):
    # Выбираем папку "inbox"
    mail.select("inbox")

    # Поиск всех непрочитанных писем
    status, messages = mail.search(None, 'UNSEEN')

    # Преобразование сообщений в список номеров писем
    mail_ids = messages[0].split()

    for mail_id in mail_ids:
        status, msg_data = mail.fetch(mail_id, "(RFC822)")
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                subject = decode_header(msg["Subject"])[0][0]
                if isinstance(subject, bytes):
                    subject = subject.decode()
                sender = decode_header(msg.get("From"))[0][0]
                if isinstance(sender, bytes):
                    sender = sender.decode()
                print("\nFrom:", sender)

                if sender == '<robot@robokassa.ru>' and subject == 'Notification from ROBOKASSA':
                    print("Subject:", subject)# Если письмо является multipart
                    if msg.is_multipart():
                        for part in msg.walk():
                            content_type = part.get_content_type()
                            content_disposition = str(part.get("Content-Disposition"))

                            try:
                                # Получение содержимого письма
                                body = part.get_payload(decode=True).decode()
                                print("  Body:", body)
                            except:
                                pass
                    else:
                        # Получение содержимого письма
                        content_type = msg.get_content_type()
                        body = msg.get_payload(decode=True).decode()
                        body = body.split('\n')
                        if body[0] == "Получена оплата:\r":
                            ind_id = body[3].split()[-1]
                            print("Получена оплата от ", ind_id)
                            await renew_subscription(ind_id, bot)
                            await set_success_true(ind_id)
                        else:
                            print('Непонятное сообщение от Robokassa')

async def main():
    username = "jackee.everyday.bot@gmail.com"
    password = "mhla ozkc rusx ccil"  # Используйте пароль приложения, если включена двухфакторная аутентификация

    mail = connect_to_mail(username, password)
    await Tortoise.init(
        db_url='mysql://root:lqsMY@localhost:3306/bot_bjym',
        modules={'models': ['real_core.database.models']},
    )
    await Tortoise.generate_schemas()

    try:
        while True:
            await check_new_mail(mail)
            # Пауза между проверками (например, 10 секунд)
            await asyncio.sleep(10)
    except KeyboardInterrupt:
        print("Program interrupted.")
    finally:
        mail.logout()

if __name__ == "__main__":
    bot = Bot(token=settings.bots.bot_token)
    asyncio.run(main())
