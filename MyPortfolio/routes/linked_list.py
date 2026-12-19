
from flask import Blueprint, render_template, request, jsonify, session


linked_list_bp = Blueprint("linked_list", __name__)


# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    # Insert at a specific position (zero-based)
    def insert_at_position(self, data, position):
        if position < 0:
            return False

        if position == 0:
            self.insert_at_beginning(data)
            return True

        current = self.head
        index = 0

        while current and index < position - 1:
            current = current.next
            index += 1

        if current is None:
            return False

        new_node = Node(data)
        new_node.next = current.next
        current.next = new_node

        return True

    # Delete a node by value
    def delete(self, data):
        if self.head is None:
            return False

        if self.head.data == data:
            self.head = self.head.next
            return True

        current = self.head

        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return True

            current = current.next

        return False

    # Search for a value
    def search(self, data):
        current = self.head
        position = 0

        while current:
            if current.data == data:
                return position

            current = current.next
            position += 1

        return -1

    # Traverse the linked list
    def traverse(self):
        values = []
        current = self.head

        while current:
            values.append(current.data)
            current = current.next

        return values


# Rebuild the linked list from the current session
def get_linked_list():
    linked_list = LinkedList()

    for value in session.get("linked_list_values", []):
        linked_list.insert_at_end(value)

    return linked_list


# Save linked list values in the session
def save_linked_list(linked_list):
    session["linked_list_values"] = linked_list.traverse()
    session.modified = True


# Main linked list page
@linked_list_bp.route("/linked-list")
def linked_list():
    return render_template("linked_list.html")


# Handle linked list operations
@linked_list_bp.route("/linked-list/operation", methods=["POST"])
def linked_list_operation():

    data = request.get_json(silent=True) or {}

    action = data.get("action")
    value = data.get("value")

    linked_list = get_linked_list()
    message = ""

    try:

        # Insert at beginning
        if action == "insert_beginning":
            if value is None or str(value).strip() == "":
                return jsonify({"success": False, "message": "Enter a value."}), 400

            linked_list.insert_at_beginning(value)
            message = f"{value} inserted at the beginning."

        # Insert at end
        elif action == "insert_end":
            if value is None or str(value).strip() == "":
                return jsonify({"success": False, "message": "Enter a value."}), 400

            linked_list.insert_at_end(value)
            message = f"{value} inserted at the end."

        # Insert at position
        elif action == "insert_position":
            if value is None or str(value).strip() == "":
                return jsonify({"success": False, "message": "Enter a value."}), 400

            position = int(data.get("position", -1))

            if not linked_list.insert_at_position(value, position):
                return jsonify({
                    "success": False,
                    "message": "Invalid position."
                }), 400

            message = f"{value} inserted at position {position}."

        # Delete
        elif action == "delete":
            if value is None or str(value).strip() == "":
                return jsonify({"success": False, "message": "Enter a value."}), 400

            if not linked_list.delete(value):
                return jsonify({
                    "success": False,
                    "message": f"{value} was not found."
                }), 404

            message = f"{value} deleted successfully."

        # Search
        elif action == "search":
            if value is None or str(value).strip() == "":
                return jsonify({"success": False, "message": "Enter a value."}), 400

            position = linked_list.search(value)

            if position == -1:
                message = f"{value} was not found."
            else:
                message = f"{value} found at position {position}."

        # Traverse
        elif action == "traverse":
            values = linked_list.traverse()
            message = "Linked list is empty." if not values else "Traversal completed."

        # Reset
        elif action == "reset":
            linked_list = LinkedList()
            message = "Linked list cleared."

        else:
            return jsonify({
                "success": False,
                "message": "Invalid operation."
            }), 400

        # Save changes after modification
        if action in [
            "insert_beginning",
            "insert_end",
            "insert_position",
            "delete",
            "reset"
        ]:
            save_linked_list(linked_list)

        return jsonify({
            "success": True,
            "message": message,
            "values": linked_list.traverse()
        })

    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "message": "Please enter a valid value and position."
        }), 400
