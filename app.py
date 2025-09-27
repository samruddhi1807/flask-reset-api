from flask import Flask, request, jsonify, make_response, url_for

app = Flask(__name__)

# in-memory users
users = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com", "age": 30},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com", "age": 25}
}

def next_id():
    return max(users.keys()) + 1 if users else 1

@app.route("/")
def home():
    return jsonify({"message": "User API. Try /users"})

@app.route("/users", methods=["GET"])
def list_users():
    return jsonify(list(users.values()))

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request must be JSON"}), 400
    uid = next_id()
    user = {
        "id": uid,
        "name": data.get("name"),
        "email": data.get("email"),
        "age": data.get("age")
    }
    users[uid] = user
    resp = make_response(jsonify(user), 201)
    resp.headers['Location'] = url_for('get_user', user_id=uid)
    return resp

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    data = request.get_json()
    if "name" in data:
        user["name"] = data["name"]
    if "email" in data:
        user["email"] = data["email"]
    if "age" in data:
        user["age"] = data["age"]
    return jsonify(user)

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    users.pop(user_id)
    return '', 204

if __name__ == "__main__":
    app.run(debug=True)
