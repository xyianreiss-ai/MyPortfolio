
from flask import Blueprint, render_template, request, jsonify, session

stack_bp = Blueprint("stack", __name__)


# Rebuild stack from the current session
def get_stack():
    return session.get("stack_values", [])


# Save stack values in the session
def save_stack(stack):
    session["stack_values"] = stack
    session.modified = True


# Main stack page
@stack_bp.route("/stack")
def stack():
    return render_template("stack.html")


# Handle stack operations
@stack_bp.route("/stack/operation", methods=["POST"])
def stack_operation():

    data = request.get_json(silent=True) or {}

    action = data.get("action")
    value = data.get("value")

    stack = get_stack()
    message = ""

    # PUSH
    if action == "push":

        if value is None or str(value).strip() == "":
            return jsonify({
                "success": False,
                "message": "Enter a value to push."
            }), 400

        stack.append(value)
        message = f"{value} pushed onto the stack."

    # POP
    elif action == "pop":

        if not stack:
            return jsonify({
                "success": False,
                "message": "Stack is empty. Nothing to pop."
            }), 400

        removed = stack.pop()
        message = f"{removed} popped from the stack."

    # PEEK
    elif action == "peek":

        if not stack:
            return jsonify({
                "success": False,
                "message": "Stack is empty. Nothing to peek."
            }), 400

        message = f"Top element is {stack[-1]}."

    # DISPLAY
    elif action == "display":

        if not stack:
            message = "Stack is empty."
        else:
            message = "Stack displayed successfully."

    # RESET
    elif action == "reset":

        stack = []
        message = "Stack cleared successfully."

    else:
        return jsonify({
            "success": False,
            "message": "Invalid operation."
        }), 400

    # Save changes after modification
    if action in ["push", "pop", "reset"]:
        save_stack(stack)

    return jsonify({
        "success": True,
        "message": message,
        "values": stack,
        "top": stack[-1] if stack else None,
        "count": len(stack)
    })
