# Notes CRUD API (FastAPI + SQLite)

## 1. Open the project folder in VS Code

## 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## 3. Start the API

```powershell
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to try the endpoints.

## 4. Run tests

Open a second terminal in this folder and run:

```powershell
python -m pytest -v
```

The tests use a temporary SQLite database, so they do not modify your real `notes.db`.

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/notes` | Create a note |
| GET | `/notes` | List notes |
| GET | `/notes/{note_id}` | Get one note |
| PUT | `/notes/{note_id}` | Update a note |
| DELETE | `/notes/{note_id}` | Delete a note |
| POST | `/messages` | Store a chat message |
| GET | `/messages` | List chat messages |
