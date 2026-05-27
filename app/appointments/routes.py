from flask import render_template, redirect, url_for
from app.appointments import bp_appointments
from app import db
from app.models import Appointment, Doctor, Patient
from app.forms.appointment_form import AppointmentForm


@bp_appointments.route("/")
def list():
    appointments = Appointment.query.all()
    return render_template("appointments/list.html", appointments=appointments)


@bp_appointments.route("/create", methods=["GET", "POST"])
def create():
    form = AppointmentForm()

    form.doctor_id.choices = [(d.id, d.nombre) for d in Doctor.query.all()]
    form.patient_id.choices = [(p.id, p.nombre) for p in Patient.query.all()]

    if form.validate_on_submit():
        cita = Appointment(
            fecha=form.fecha.data,
            hora=form.hora.data,
            doctor_id=form.doctor_id.data,
            patient_id=form.patient_id.data
        )
        db.session.add(cita)
        db.session.commit()
        return redirect(url_for("appointments.list"))

    return render_template("appointments/create.html", form=form)


@bp_appointments.route("/delete/<int:id>")
def delete(id):
    cita = Appointment.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()
    return redirect(url_for("appointments.list"))