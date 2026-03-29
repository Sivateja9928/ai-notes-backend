from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create the app
app = FastAPI(title="AI Notes API")

# This defines what a Note looks like
class Note(BaseModel):
    text: str

# Our temporary database — just a list
notes = []
current_id = 1
# HOME
@app.get("/")
def home():
    return {"message": "Welcome to AI Notes API! 🚀"}

# ADD A NOTE
@app.post("/notes")
def add_note(note_input: Note):
    global current_id
    notes.append({"id": current_id, "text": note_input.text})
    current_id += 1
    return {"message": "Note added!", "id": current_id - 1, "text": note_input.text}

# GET ALL NOTES
@app.get("/notes")
def get_notes():
    if len(notes) == 0:
        return {"message": "No notes yet!", "notes": []}
    return {"total": len(notes), "notes": notes}

# DELETE 
@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": f"Note {note_id} deleted!"}
    raise HTTPException(status_code=404, detail="Note not found!")

# UPDATE 
@app.put("/notes/{note_id}")
def update_note(note_id: int, note_input: Note):
    for note in notes:
        if note["id"] == note_id:
            note["text"] = note_input.text
            return {"message": f"Note {note_id} updated!", "id": note_id, "text": note["text"]}
    raise HTTPException(status_code=404, detail="Note not found!")


# SUMMARIZE TEXT
class TextInput(BaseModel):
    text: str
    max_sentences: int = 2  # Fix 3: configurable summary length

@app.post("/summarize")
def summarize(data: TextInput):  # Fix 1: renamed from input to data
    text = data.text.strip()  # Fix 4: handle extra spaces

    # Fix 6: validate empty input
    if not text:
        raise HTTPException(status_code=400, detail="Text cannot be empty!")

    # Fix 2 & 5: track which method was used
    method = "sentence-based"

    # If text is short, no need to summarize
    if len(text.split()) <= 20:
        return {
            "original": {
                "word_count": len(text.split())
            },
            "summary": {
                "text": text,
                "word_count": len(text.split())
            },
            "method": "text already short"
        }

    # Split into sentences
    sentences = text.replace("!", ".").replace("?", ".").split(".")
    sentences = [s.strip() for s in sentences if s.strip()]

    # Fix 2: fallback if no punctuation found
    if len(sentences) < 2:
        method = "word-based fallback"
        words = text.split()
        summary = " ".join(words[:30]) + "..."
    else:
        # Fix 3: use max_sentences from input
        summary = ". ".join(sentences[:data.max_sentences]) + "."

    # Fix 7: structured response
    return {
        "original": {
            "word_count": len(text.split())
        },
        "summary": {
            "text": summary,
            "word_count": len(summary.split())
        },
        "method": method  # Fix 5: show which method was used
    }