from flask import render_template, redirect, url_for
from app.patients import bp_patients
from app import db
from app.models import Patient
from app.forms.patient_form import PatientForm


@bp_patients.route("/")
def list():
    patients = Patient.query.all()
    return render_template("patients/list.html", patients=patients)


@bp_patients.route("/create", methods=["GET", "POST"])
def create():
    form = PatientForm()

    if form.validate_on_submit():
        patient = Patient(
            nombre=form.nombre.data,
            telefono=form.telefono.data
        )
        db.session.add(patient)
        db.session.commit()
        return redirect(url_for("patients.list"))

    return render_template("patients/create.html", form=form)


@bp_patients.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    patient = Patient.query.get_or_404(id)
    form = PatientForm(obj=patient)

    if form.validate_on_submit():
        patient.nombre = form.nombre.data
        patient.telefono = form.telefono.data
        db.session.commit()
        return redirect(url_for("patients.list"))

    return render_template("patients/create.html", form=form)


@bp_patients.route("/delete/<int:id>")
def delete(id):
    patient = Patient.query.get_or_404(id)
    db.session.delete(patient)
    db.session.commit()
    return redirect(url_for("patients.list"))