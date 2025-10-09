import smtplib
from dotenv import load_dotenv
import os

load_dotenv()
text = """Привет, %friend_name%! %my_name% приглашает тебя на сайт %website%!

%website% — это новая версия онлайн-курса по программированию. 
Изучаем Python и не только. Решаем задачи. Получаем ревью от преподавателя. 

Как будет проходить ваше обучение на %website%? 

→ Попрактикуешься на реальных кейсах. 
Задачи от тимлидов со стажем от 10 лет в программировании.
→ Будешь учиться без стресса и бессонных ночей. 
Задачи не «сгорят» и не уйдут к другому. Занимайся в удобное время и ровно столько, сколько можешь.
→ Подготовишь крепкое резюме.
Все проекты — они же решение наших задачек — можно разместить на твоём GitHub. Работодатели такое оценят. 

Регистрируйся → %website%  
На курсы, которые еще не вышли, можно подписаться и получить уведомление о релизе сразу на имейл."""
url = 'https://dvmn.org/profession-ref-program/id68229947/tLP2L/'
text = text.replace('%website%', url)
name = 'Василий'
text = text.replace('%friend_name%', name)
my_name = 'Иван Иванов'
text = text.replace('%my_name%', my_name)
from_email = 'etkal8902@yandex.ru'
to_email = 'sale@stl-conteiner.ru'
heading = 'Приглашение!'
letter = '''
From: {f}
To: {t}
Subject: {h}
Content-Type: text/plain; charset="UTF-8"

{text}
'''.format(f=from_email, t=to_email, h=heading, text=text)

login = os.getenv("login")
password = os.getenv("password")
letter = letter.encode("UTF-8")
server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
server.login(login, password)
server.sendmail(from_email, to_email, letter)
server.quit()



