import os
import glob
import sys
from datetime import datetime
from flask import Flask, render_template, request
from models import db
from models import Person


def get_latest_database():
    """Find the most recently modified database file."""
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_dir = os.path.join(basedir, "database")
    db_pattern = os.path.join(db_dir, "database_*.db")
    db_files = glob.glob(db_pattern)

    if not db_files:
        raise FileNotFoundError("No database file found. Please run one of the DB reset scripts.")

    # Return the most recently modified database file
    return max(db_files, key=os.path.getmtime)


def get_app(database_path=None):
    app = Flask(__name__)
    if database_path is None:
        database_path = get_latest_database()
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + database_path
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    return app

# Check for command line argument for database path
database_path = None
if len(sys.argv) > 1:
    database_path = sys.argv[1]

app = get_app(database_path)
db.init_app(app)

@app.route('/')
def index():
    people = Person.query.all()
    return render_template('index.html', people=people)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
