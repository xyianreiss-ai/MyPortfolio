
from flask import Blueprint, render_template, request

uppercase_bp = Blueprint('uppercase', __name__)


@uppercase_bp.route('/works', methods=['GET', 'POST'])
def works():
    result = None

    if request.method == 'POST':
        input_string = request.form.get('inputString', '')
        result = input_string.upper()

    return render_template(
        'tuppercase.html',
        result=result
    )
