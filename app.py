from flask import Flask, request, jsonify

app = Flask(__name__)

todos = []

@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.json
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400
    
    todo = {"id": len(todos) + 1, "title": data["title"]}
    todos.append(todo)
    return jsonify(todo), 201

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)
    

if __name__ == "__main__":
    # penting: host=0.0.0.0 biar bisa diakses dari luar (ngrok)
    app.run(host="0.0.0.0", port=5000, debug=True)
