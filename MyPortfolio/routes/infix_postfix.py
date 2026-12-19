
from flask import Blueprint, render_template, request, jsonify
import re

infix_postfix_bp = Blueprint("infix_postfix", __name__)

PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "^": 3
}

RIGHT_ASSOCIATIVE = {"^"}

TOKEN_PATTERN = re.compile(
    r"\d+(?:\.\d+)?|[A-Za-z_]\w*|[()+\-*/^]"
)


def tokenize(expression):
    expression = expression.strip()

    if not expression:
        raise ValueError("Please enter an expression.")

    tokens = TOKEN_PATTERN.findall(expression)

    if "".join(tokens) != re.sub(r"\s+", "", expression):
        raise ValueError("Invalid characters in expression.")

    return tokens


def validate_infix(tokens):
    if not tokens:
        raise ValueError("Expression cannot be empty.")

    expect_operand = True
    parentheses = 0

    for token in tokens:

        if token == "(":
            if not expect_operand:
                raise ValueError("Missing operator before '('.")
            parentheses += 1

        elif token == ")":
            if expect_operand:
                raise ValueError("Invalid closing parenthesis.")

            parentheses -= 1

            if parentheses < 0:
                raise ValueError("Unmatched closing parenthesis.")

            expect_operand = False

        elif token in PRECEDENCE:
            if expect_operand:
                raise ValueError(
                    f"Unexpected operator '{token}'."
                )
            expect_operand = True

        else:
            if not expect_operand:
                raise ValueError(
                    "Missing operator between operands."
                )
            expect_operand = False

    if parentheses != 0:
        raise ValueError("Unmatched opening parenthesis.")

    if expect_operand:
        raise ValueError("Expression cannot end with an operator.")

    return True


def infix_to_postfix(expression):
    tokens = tokenize(expression)
    validate_infix(tokens)

    stack = []
    output = []
    steps = []

    for token in tokens:

        if token not in PRECEDENCE and token not in ("(", ")"):
            output.append(token)
            action = f"Add operand {token} to output."

        elif token == "(":
            stack.append(token)
            action = "Push '(' onto the stack."

        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())

            stack.pop()
            action = "Pop operators until '(' is found."

        else:
            while stack and stack[-1] in PRECEDENCE:

                top = stack[-1]

                should_pop = (
                    PRECEDENCE[top] > PRECEDENCE[token]
                    or (
                        PRECEDENCE[top] == PRECEDENCE[token]
                        and token not in RIGHT_ASSOCIATIVE
                    )
                )

                if not should_pop:
                    break

                output.append(stack.pop())

            stack.append(token)
            action = f"Push operator {token} onto the stack."

        steps.append({
            "token": token,
            "action": action,
            "stack": " ".join(stack) if stack else "Empty",
            "output": " ".join(output) if output else "Empty"
        })

    while stack:
        output.append(stack.pop())

    steps.append({
        "token": "END",
        "action": "Pop all remaining operators.",
        "stack": "Empty",
        "output": " ".join(output)
    })

    return " ".join(output), steps


def postfix_to_infix(expression):
    tokens = expression.split()

    if not tokens:
        raise ValueError("Please enter a postfix expression.")

    stack = []
    steps = []

    for token in tokens:

        if token in PRECEDENCE:

            if len(stack) < 2:
                raise ValueError(
                    f"Not enough operands for operator '{token}'."
                )

            right = stack.pop()
            left = stack.pop()

            combined = f"({left} {token} {right})"
            stack.append(combined)

            action = (
                f"Combine {left} and {right} using '{token}'."
            )

        elif re.fullmatch(
            r"(?:\d+(?:\.\d+)?|[A-Za-z_]\w*)", token
        ):
            stack.append(token)
            action = f"Push operand {token} onto the stack."

        else:
            raise ValueError(
                f"Invalid postfix token: '{token}'."
            )

        steps.append({
            "token": token,
            "action": action,
            "stack": " | ".join(stack) if stack else "Empty"
        })

    if len(stack) != 1:
        raise ValueError(
            "Invalid postfix expression. Check the number of operators and operands."
        )

    steps.append({
        "token": "END",
        "action": "Conversion completed.",
        "stack": stack[0]
    })

    return stack[0], steps


@infix_postfix_bp.route("/infix-postfix")
def converter():
    return render_template("infix_postfix.html")


@infix_postfix_bp.route(
    "/infix-postfix/convert",
    methods=["POST"]
)
def convert():

    data = request.get_json(silent=True) or {}

    expression = str(data.get("expression", "")).strip()
    conversion_type = data.get("type")

    try:

        if conversion_type == "infix_to_postfix":

            result, steps = infix_to_postfix(expression)

        elif conversion_type == "postfix_to_infix":

            result, steps = postfix_to_infix(expression)

        else:
            raise ValueError("Invalid conversion type.")

        return jsonify({
            "success": True,
            "result": result,
            "steps": steps
        })

    except ValueError as error:

        return jsonify({
            "success": False,
            "message": str(error)
        }), 400
