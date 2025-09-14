from app import app
from models import db
from models import Person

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
    print(f"Successfully seeded database with {len(sample_people)} sample people!")