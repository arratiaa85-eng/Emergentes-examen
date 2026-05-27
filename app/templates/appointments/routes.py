from flask import render_template, request, redirect
from app.appointments import bp_appointments
from app.models import Appointment, Doctor, Patient
from app import db


@bp_appointments.route("/")
def index():
    appts = Appointment.query.all()
    return render_template("appointments/index.html", appts=appts)


@bp_appointments.route("/create", methods=["GET", "POST"])
def create():

    doctors = Doctor.query.all()
    patients = Patient.query.all()

    if request.method == "POST":

        a = Appointment(
            date=request.form["date"],
            time=request.form["time"],
            doctor_id=request.form["doctor_id"],
            patient_id=request.form["patient_id"]
        )

        db.session.add(a)
        db.session.commit()
        return redirect("/appointments")

    return render_template("appointments/create.html",
                           doctors=doctors,
                           patients=patients)