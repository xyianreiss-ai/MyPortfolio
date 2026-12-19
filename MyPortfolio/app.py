
from dotenv import load_dotenv

load_dotenv()

from flask import Flask

from routes import (
    main_bp,
    uppercase_bp,
    circle_bp,
    triangle_bp,
    linked_list_bp,
    stack_bp,
    infix_postfix_bp,
    queue_bp,
    deque_bp,
    sorting_bp
)

app = Flask(__name__)

app.secret_key = "replace-this-with-a-random-secret-key"

# Register all application routes
app.register_blueprint(main_bp)
app.register_blueprint(uppercase_bp)
app.register_blueprint(circle_bp)
app.register_blueprint(triangle_bp)
app.register_blueprint(linked_list_bp)
app.register_blueprint(stack_bp)
app.register_blueprint(infix_postfix_bp)
app.register_blueprint(queue_bp)
app.register_blueprint(deque_bp)
app.register_blueprint(sorting_bp)

if __name__ == "__main__":
    app.run(debug=True)
