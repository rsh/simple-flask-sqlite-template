import os
from datetime import datetime
from flask import Flask
from models import db
from models import Person

def get_app():
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_dir = os.path.join(basedir, "database")
    os.makedirs(db_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    database_path = os.path.join(db_dir, f"database_{timestamp}.db")

    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + database_path
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    return app, database_path

app, database_path = get_app()
db.init_app(app)

with app.app_context():
    db.drop_all()
    db.create_all()

    sample_people = [
        {
            'first_name': 'John',
            'last_name': 'Doe',
            'age': 28,
        },
        {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'age': 34,
        },
        {
            'first_name': 'Michael',
            'last_name': 'Johnson',
            'age': 42,
        },
        {
            'first_name': 'Sarah',
            'last_name': 'Williams',
            'age': 29,
        },
        {
            'first_name': 'David',
            'last_name': 'Brown',
            'age': 31,
        },
        {
            'first_name': 'Emily',
            'last_name': 'Davis',
            'age': 26,
        }
    ]

    for person_data in sample_people:
        person = Person(**person_data)
        db.session.add(person)

    db.session.commit()
    print(f"Database created: {os.path.basename(database_path)}")
    print(f"Successfully seeded database with {len(sample_people)} sample people!")