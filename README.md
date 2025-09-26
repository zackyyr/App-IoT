# Flask Todo API with Ngrok

A simple **Flask REST API** for managing todos.  
Supports CRUD (Create, Read, Update, Delete) and can be exposed publicly using **Ngrok**.

---

## 🚀 Features
- [x] Create a todo
- [x] Get all todos
- [x] Update a todo
- [x] Delete a todo
- [x] Expose API via **Ngrok**

---

## 📦 Installation

1. Clone this repo:
   ```bash
   git clone https://github.com/your-username/flask-todo-ngrok.git
   cd flask-todo-ngrok
   ```

2. Create and activate virtualenv:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # macOS/Linux
   .venv\Scripts\activate      # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🛠 Running the App

1. Run Flask:
   ```bash
   python3 app.py
   ```
   By default it runs on `http://127.0.0.1:5000`

2. Run Ngrok (new terminal):
   ```bash
   ngrok http 5000
   ```
   Copy the generated **ngrok URL** (e.g. `https://1234-xxxx.ngrok-free.app`).

---

## 📡 API Endpoints

### Create Todo
```http
POST /todos
Content-Type: application/json

{
  "title": "Belajar Flask via Ngrok"
}
```

### Get All Todos
```http
GET /todos
```

### Update Todo
```http
PUT /todos/<title>
Content-Type: application/json

{
  "done": true
}
```

### Delete Todo
```http
DELETE /todos/<title>
```

---

## 🔧 Example with cURL

```bash
curl -X POST https://<your-ngrok-url>/todos   -H "Content-Type: application/json"   -d '{"title": "Belajar Flask via Ngrok"}'
```

Response:
```json
{
  "id": 1,
  "title": "Belajar Flask via Ngrok",
  "done": false
}
```

---

## 🗒 Notes
- Currently, todos are stored **in-memory only** → data will be lost if server restarts.
- You can upgrade to SQLite/Postgres with SQLAlchemy for persistence.

---

## 📄 License
MIT
