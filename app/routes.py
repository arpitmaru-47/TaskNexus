from flask import Blueprint, jsonify, request
from bson import ObjectId
from app.database import tasks_collection

main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "TaskNexus",
        "status": "running"
    }), 200


@main.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# CREATE TASK
@main.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}

    if not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    task = {
        "title": data["title"],
        "description": data.get("description", ""),
        "completed": False
    }

    result = tasks_collection.insert_one(task)

    return jsonify({
        "message": "Task created",
        "task_id": str(result.inserted_id)
    }), 201


# GET ALL TASKS
@main.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = []

    for task in tasks_collection.find():
        task["_id"] = str(task["_id"])
        tasks.append(task)

    return jsonify(tasks), 200


# GET SINGLE TASK
@main.route("/tasks/<task_id>", methods=["GET"])
def get_task(task_id):
    if not ObjectId.is_valid(task_id):
        return jsonify({"error": "Invalid task ID"}), 400

    task = tasks_collection.find_one({"_id": ObjectId(task_id)})

    if not task:
        return jsonify({"error": "Task not found"}), 404

    task["_id"] = str(task["_id"])

    return jsonify(task), 200


# UPDATE TASK
@main.route("/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    if not ObjectId.is_valid(task_id):
        return jsonify({"error": "Invalid task ID"}), 400

    data = request.get_json(silent=True) or {}

    updates = {}

    for field in ["title", "description", "completed"]:
        if field in data:
            updates[field] = data[field]

    if not updates:
        return jsonify({"error": "No valid fields provided"}), 400

    result = tasks_collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": updates}
    )

    if result.matched_count == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task updated"}), 200


# DELETE TASK
@main.route("/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    if not ObjectId.is_valid(task_id):
        return jsonify({"error": "Invalid task ID"}), 400

    result = tasks_collection.delete_one({"_id": ObjectId(task_id)})

    if result.deleted_count == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted"}), 200
