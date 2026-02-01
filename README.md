# Flask Notes / TODO App

A simple web application to manage notes and tasks built with **Flask**, **SQLAlchemy**, and **PostgreSQL**.  
Features include creating, editing, deleting, and marking notes as completed, with tag filtering and due dates.

---

## Features

- Create, edit, and delete notes
- Mark notes as completed
- Tagging and filtering by tags
- Set due dates for tasks
- RESTful API for backend

---

## Tech Stack

- **Backend:** Flask, Flask-SQLAlchemy, Flask-Migrate
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS, Vanilla JS (Vibe coding)
- **Server:** Gunicorn (for production)

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/notes-app.git
cd notes-app
````

2. Create a virtual environment and activate it:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up environment variables:

Create a `.env` file in the root:

```env
FLASK_APP=run.py
FLASK_ENV=development
SQLALCHEMY_DATABASE_URI=postgresql://notes_user:password@localhost/notes_db
SECRET_KEY=your_secret_key_here
```

5. Initialize the database:

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

6. Run the development server:

```bash
flask run
```

---

## Production

Use **Gunicorn** to run the app in production:

```bash
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

---

## API Endpoints

* `GET /notes` – fetch all notes
* `GET /notes/<id>` – fetch a single note
* `POST /notes` – create a new note
* `PUT /notes/<id>` – update a note
* `DELETE /notes/<id>` – delete a note

All endpoints return JSON.

---

## Project Structure

```
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── extensions.py
│   ├── routes.py
│   └── templates/
│       └── index.html
├── migrations/
├── .venv/
├── run.py
├── requirements.txt
└── README.md
```

---

## Contributing

1. Fork the repository
2. Create a new branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m 'Add feature'`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Create a pull request

---

## License

MIT License
