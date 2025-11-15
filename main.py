from flask import Flask
import random 

app = Flask(__name__)
facts_list = [
    "Согласно исследованию, проведенному в 2018 году, более 50% людей в возрасте от 18 до 34 лет считают себя зависимыми от своих смартфонов.",
    "Элон Маск, Шерил Сэндберг и Билл Гейтс ограничивают время, которое их дети проводят с цифровыми устройствами.",
]
games = [
    'орел'
    'решка'
]
@app.route("/")
def index():
    return '''
    <h1>Привет! Здесь ты можешь узнать пару интересных фактов о технологических зависимостях!</h1>
    <a href="/random_fact">Посмотреть случайный факт!</a>
    '''

@app.route("/random_fact")
def random_fact():
    return f'''
    <h2>Случайный факт:</h2>
    <p>{random.choice(facts_list)}</p>'''

@app.route("/secret")
def secret():
    return f'''<h1>Ты нашёл тайную страницу!
    Перейди по ссылке чтоьы поиграть </h1>
     <a href="/game">Играть!</a>'''
@app.route("/game")
def game():
    return f'''
    <p>{random.choice(games)}</p>'''


if __name__ == "__main__":
    app.run(debug=True)