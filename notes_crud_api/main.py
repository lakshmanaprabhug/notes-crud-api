from fastapi import FastAPI, HTTPException
from database import get_connection, create_tables
from models import Note, Message

app = FastAPI(title="Notes CRUD API")

# Create the database tables when the application starts.
create_tables()


@app.post("/notes", status_code=201)
def create_note(note: Note):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (note.title, note.content)
    )
    connection.commit()
    note_id = cursor.lastrowid
    connection.close()

    return {"id": note_id, "title": note.title, "content": note.content}


@app.get("/notes")
def get_notes():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM notes ORDER BY id")
    notes = cursor.fetchall()
    connection.close()
    return [dict(note) for note in notes]


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM notes WHERE id = ?", (note_id,))
    note = cursor.fetchone()
    connection.close()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return dict(note)


@app.put("/notes/{note_id}")
def update_note(note_id: int, note: Note):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE notes SET title = ?, content = ? WHERE id = ?",
        (note.title, note.content, note_id)
    )
    connection.commit()
    updated = cursor.rowcount
    connection.close()

    if updated == 0:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"message": "Note updated successfully"}


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    if deleted == 0:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"message": "Note deleted successfully"}


@app.post("/messages", status_code=201)
def create_message(message: Message):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO messages (sender, message) VALUES (?, ?)",
        (message.sender, message.message)
    )
    connection.commit()
    message_id = cursor.lastrowid
    connection.close()

    return {
        "id": message_id,
        "sender": message.sender,
        "message": message.message
    }


@app.get("/messages")
def get_messages():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM messages ORDER BY id")
    messages = cursor.fetchall()
    connection.close()
    return [dict(message) for message in messages]
