from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)


menu = {
    "Понедельник": ["Лагман", "Самса", "Компот"],
    "Вторник": ["Борщ", "Рис с Курицей", "Чай"],
    "Среда": ["Гречка с Мясом", "Куриный бульон", "Сок"],
    "Четверг": ["Макароны с Курицей", "Котлета Говядина", "Компот"],
    "Пятница": ["Рис с тушенкой", "Бешбармак", "Чай"]
}


def get_today_day():

    weekday = datetime.now().weekday()
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница"]
    if 0 <= weekday <= 4:
        return days[weekday]
    else:

        return "Понедельник"

@app.route('/')
def index():
    today = get_today_day()
    todays_menu = menu.get(today, [])
    return render_template('index.html', day=today, menu=todays_menu)

@app.route('/menu')
def full_menu():
    return render_template('full_menu.html', full_menu=menu)

if __name__ == '__main__':
    app.run(debug=True)
