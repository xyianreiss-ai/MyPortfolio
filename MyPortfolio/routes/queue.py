
from flask import Blueprint, render_template, request, jsonify, session

queue_bp = Blueprint("queue", __name__)


def get_queue():
    return session.get("queue_values", [])


def save_queue(queue):
    session["queue_values"] = queue
    session.modified = True


@queue_bp.route("/queue")
def queue_page():
    return render_template("queue.html")


@queue_bp.route("/queue/operation", methods=["POST"])
def queue_operation():

    data = request.get_json(silent=True) or {}

    action = data.get("action")
    value = data.get("value")

    queue = get_queue()
    message = ""

    if action == "enqueue":

        if value is None or str(value).strip() == "":
            return jsonify({
                "success": False,
                "message": "Enter a value to enqueue."
            }), 400

        queue.append(str(value).strip())
        message = f"{value} added to the rear of the queue."

    elif action == "dequeue":

        if not queue:
            return jsonify({
                "success": False,
                "message": "Queue is empty. Nothing to dequeue."
            }), 400

        removed = queue.pop(0)
        message = f"{removed} removed from the front of the queue."

    elif action == "peek":

        if not queue:
            return jsonify({
                "success": False,
                "message": "Queue is empty. Nothing to peek."
            }), 400

        message = f"Front element is {queue[0]}."

    elif action == "display":

        message = (
            "Queue is empty."
            if not queue
            else "Queue displayed successfully."
        )

    elif action == "reset":

        queue = []
        message = "Queue cleared successfully."

    else:

        return jsonify({
            "success": False,
            "message": "Invalid operation."
        }), 400

    if action in ["enqueue", "dequeue", "reset"]:
        save_queue(queue)

    return jsonify({
        "success": True,
        "message": message,
        "values": queue,
        "front": queue[0] if queue else None,
        "rear": queue[-1] if queue else None,
        "count": len(queue)
    })
