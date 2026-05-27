from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask import render_template

db = SQLAlchemy()
migrate = Migrate()


def create_app():

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///healthflow.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "healthflow-secret"

    db.init_app(app)
    migrate.init_app(app, db)

    # Blueprints
    from app.doctors import bp_doctors
    from app.patients import bp_patients
    from app.appointments import bp_appointments

    app.register_blueprint(bp_doctors, url_prefix="/doctors")
    app.register_blueprint(bp_patients, url_prefix="/patients")
    app.register_blueprint(bp_appointments, url_prefix="/appointments")

    @app.route("/")
    def home():
        return render_template("dashboard.html")

    return app