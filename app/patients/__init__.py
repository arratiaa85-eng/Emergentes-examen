from flask import Blueprint

bp_patients = Blueprint("patients", __name__)

from app.patients import routes