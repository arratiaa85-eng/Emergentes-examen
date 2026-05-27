from flask import Blueprint

bp_appointments = Blueprint("appointments", __name__)

from app.appointments import routes