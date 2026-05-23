from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///animals.db'

db = SQLAlchemy(app)


class Animal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))


@app.route('/')
def home():

    animals = Animal.query.all()

    text = ""

    for animal in animals:
        text += f"{animal.name}<br>"

    return text


@app.route('/add/<name>')
def add(name):

    animal = Animal(name=name)

    db.session.add(animal)
    db.session.commit()

    return "Animal Added"


if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
