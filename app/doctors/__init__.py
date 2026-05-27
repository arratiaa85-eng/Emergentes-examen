from flask import Blueprint

bp_doctors = Blueprint("doctors", __name__)

from app.doctors import routes