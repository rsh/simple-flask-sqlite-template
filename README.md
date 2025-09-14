# Simple Flask SQLite Template

A minimal Flask web application template with SQLite database integration.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Initialize and seed the database:
```bash
cd flask
python reset_and_seed_db.py
```

## Running the Application

```bash
cd flask
python app.py
```

The application will be available at `http://localhost:5000`

## Database Management

- **Reset database**: `python reset_db.py`
- **Reset and seed database**: `python reset_and_seed_db.py`