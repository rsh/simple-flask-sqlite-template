import os
from datetime import datetime
from flask import Flask
from models import db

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

print(f"Database created: {os.path.basename(database_path)}")
