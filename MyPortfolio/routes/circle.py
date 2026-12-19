
from flask import Blueprint, render_template, request
import math

circle_bp = Blueprint('circle', __name__)


@circle_bp.route('/works/area/circle', methods=['GET', 'POST'])
def circle():
    result = None
    error = None

    if request.method == 'POST':
        try:
            radius = float(request.form.get('radius', ''))

            if radius < 0:
                error = "Radius cannot be negative."
            else:
                result = math.pi * radius ** 2

        except ValueError:
            error = "Please enter a valid number."

    return render_template(
        'circle.html',
        result=result,
        error=error
    )
