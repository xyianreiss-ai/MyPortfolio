
from flask import Blueprint, render_template, request, jsonify, session

deque_bp = Blueprint("deque", __name__)


def get_deque():
    return session.get("deque_values", [])


def save_deque(values):
    session["deque_values"] = values
    session.modified = True


@deque_bp.route("/deque")
def deque_page():
    return render_template("deque.html")


@deque_bp.route("/deque/operation", methods=["POST"])
def deque_operation():

    data = request.get_json(silent=True) or {}

    action = data.get("action")
    value = data.get("value")

    values = get_deque()
    message = ""

    if action == "insert_front":

        if value is None or str(value).strip() == "":
            return jsonify({
                "success": False,
                "message": "Enter a value to insert."
            }), 400

        values.insert(0, str(value).strip())
        message = f"{value} inserted at the front."

    elif action == "insert_rear":

        if value is None or str(value).strip() == "":
            return jsonify({
                "success": False,
                "message": "Enter a value to insert."
            }), 400

        values.append(str(value).strip())
        message = f"{value} inserted at the rear."

    elif action == "delete_front":

        if not values:
            return jsonify({
                "success": False,
                "message": "Deque is empty. Nothing to delete."
            }), 400

        removed = values.pop(0)
        message = f"{removed} deleted from the front."

    elif action == "delete_rear":

        if not values:
            return jsonify({
                "success": False,
                "message": "Deque is empty. Nothing to delete."
            }), 400

        removed = values.pop()
        message = f"{removed} deleted from the rear."

    elif action == "peek_front":

        if not values:
            return jsonify({
                "success": False,
                "message": "Deque is empty. Nothing to peek."
            }), 400

        message = f"Front element is {values[0]}."

    elif action == "peek_rear":

        if not values:
            return jsonify({
                "success": False,
                "message": "Deque is empty. Nothing to peek."
            }), 400

        message = f"Rear element is {values[-1]}."

    elif action == "display":

        message = (
            "Deque is empty."
            if not values
            else "Deque displayed successfully."
        )

    elif action == "reset":

        values = []
        message = "Deque cleared successfully."

    else:

        return jsonify({
            "success": False,
            "message": "Invalid operation."
        }), 400

    if action in [
        "insert_front",
        "insert_rear",
        "delete_front",
        "delete_rear",
        "reset"
    ]:
        save_deque(values)

    return jsonify({
        "success": True,
        "message": message,
        "values": values,
        "front": values[0] if values else None,
        "rear": values[-1] if values else None,
        "count": len(values)
    })
