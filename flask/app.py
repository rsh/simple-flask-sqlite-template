import os
from flask import Flask, render_template, request
from models import db
from models import Person
from sqlalchemy import or_


def get_app():
    basedir = os.path.abspath(os.path.dirname(__file__))

    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(
        basedir, "database.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    return app

app = get_app()
db.init_app(app)

@app.route('/')
def index():
    people = Person.query.all()
    return render_template('index.html', people=people)

if __name__ == '__main__':
    app.run(debug=True, port=5000)