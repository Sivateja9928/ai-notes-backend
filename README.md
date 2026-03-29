# 🚀 AI Notes Backend API

A RESTful Notes API built with **FastAPI** featuring full CRUD operations and intelligent text summarization.

---

## 🎯 Motivation

This project was built to understand backend development fundamentals using FastAPI while integrating simple NLP-based text summarization.

It focuses on designing clean REST APIs, handling real-world edge cases, and structuring responses in a scalable way.

---

## ✨ Features

* ➕ Add notes
* 📋 Get all notes
* ✏️ Update notes
* 🗑️ Delete notes
* 🤖 Summarize long text (with fallback mechanism)

---

## 🚀 Highlights

* Designed RESTful API using proper HTTP methods (GET, POST, PUT, DELETE)
* Implemented structured request validation using Pydantic
* Built rule-based text summarization with sentence segmentation
* Added fallback mechanism for text without punctuation
* Handled edge cases like empty input and short text

---

## 🛠️ Tech Stack

* Python 3.14
* FastAPI
* Uvicorn
* Pydantic

---

## ▶️ How to Run

1. Clone the repository:
   git clone https://github.com/YOURUSERNAME/ai-notes-backend.git

2. Navigate into the project:
   cd ai-notes-backend

3. Create virtual environment:
   python -m venv venv

4. Activate virtual environment:
   venv\Scripts\activate

5. Install dependencies:
   pip install fastapi uvicorn pydantic

6. Start the server:
   uvicorn main:app --reload

7. Open API docs:
   http://127.0.0.1:8000/docs

---

## 📡 API Endpoints

| Method | Endpoint    | Description     |
| ------ | ----------- | --------------- |
| GET    | /           | Welcome message |
| POST   | /notes      | Add a new note  |
| GET    | /notes      | Get all notes   |
| PUT    | /notes/{id} | Update a note   |
| DELETE | /notes/{id} | Delete a note   |
| POST   | /summarize  | Summarize text  |

---

## 🤖 Summarization Feature

The summarization endpoint supports:

* ✅ Sentence-based summarization
* ✅ Word-based fallback (for text without punctuation)
* ✅ Configurable summary length via `max_sentences`
* ✅ Input validation for empty text

### Example Request:

```json
{
  "text": "Your long text here...",
  "max_sentences": 2
}
```

### Example Response:

```json
{
  "original": {
    "word_count": 50
  },
  "summary": {
    "text": "Summarized text.",
    "word_count": 10
  },
  "method": "sentence-based"
}
```

---

## 🔧 Example cURL

curl -X POST "http://127.0.0.1:8000/summarize" 
-H "Content-Type: application/json" 
-d '{"text": "Long text here...", "max_sentences": 2}'

---

## ⚠️ Limitations

* Data is stored in-memory and resets when the server restarts
* Summarization is rule-based and not ML-based

---

## 👨‍💻 Author

Built by Sivateja Sivarathri
