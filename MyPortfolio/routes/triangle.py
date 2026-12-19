
from flask import Blueprint, render_template, request

triangle_bp = Blueprint('triangle', __name__)


@triangle_bp.route('/works/area/triangle', methods=['GET', 'POST'])
def triangle():
    result = None
    error = None

    if request.method == 'POST':
        try:
            base = float(request.form.get('base', ''))
            height = float(request.form.get('height', ''))

            if base < 0 or height < 0:
                error = "Base and height cannot be negative."
            else:
                result = (base * height) / 2

        except ValueError:
            error = "Please enter valid numbers."

    return render_template(
        'triangle.html',
        result=result,
        error=error
    )
