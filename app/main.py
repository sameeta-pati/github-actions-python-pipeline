from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)

    tasks = [
        {"id": 1, "title": "Learn GitHub Actions", "done": False},
        {"id": 2, "title": "Build Python CI/CD project", "done": False},
    ]

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({"message": "API is running successfully"}), 200

    @app.route("/tasks", methods=["GET"])
    def get_tasks():
        return jsonify(tasks), 200

    @app.route("/tasks/<int:task_id>", methods=["GET"])
    def get_task(task_id):
        task = next((task for task in tasks if task["id"] == task_id), None)
        if task is None:
            return jsonify({"error": "Task not found"}), 404
        return jsonify(task), 200

    @app.route("/tasks", methods=["POST"])
    def add_task():
        data = request.get_json()

        if not data or "title" not in data or not data["title"].strip():
            return jsonify({"error": "Title is required"}), 400

        new_task = {
            "id": len(tasks) + 1,
            "title": data["title"].strip(),
            "done": False,
        }
        tasks.append(new_task)
        return jsonify(new_task), 201

    @app.route("/tasks/<int:task_id>", methods=["PUT"])
    def update_task(task_id):
        task = next((task for task in tasks if task["id"] == task_id), None)
        if task is None:
            return jsonify({"error": "Task not found"}), 404

        data = request.get_json()
        if not data:
            return jsonify({"error": "Request body is required"}), 400

        if "title" in data:
            if not str(data["title"]).strip():
                return jsonify({"error": "Title cannot be empty"}), 400
            task["title"] = str(data["title"]).strip()

        if "done" in data:
            if not isinstance(data["done"], bool):
                return jsonify({"error": "Done must be true or false"}), 400
            task["done"] = data["done"]

        return jsonify(task), 200

    @app.route("/tasks/<int:task_id>", methods=["DELETE"])
    def delete_task(task_id):
        task = next((task for task in tasks if task["id"] == task_id), None)
        if task is None:
            return jsonify({"error": "Task not found"}), 404

        tasks.remove(task)
        return jsonify({"message": "Task deleted successfully"}), 200

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)