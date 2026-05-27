from flask import render_template, redirect, url_for, request
from app.doctors import bp_doctors
from app import db
from app.models import Doctor
from app.forms.doctor_form import DoctorForm


@bp_doctors.route("/")
def list():
    doctors = Doctor.query.all()
    return render_template("doctors/list.html", doctors=doctors)


@bp_doctors.route("/create", methods=["GET", "POST"])
def create():
    form = DoctorForm()

    if form.validate_on_submit():
        doctor = Doctor(
            nombre=form.nombre.data,
            especialidad=form.especialidad.data
        )
        db.session.add(doctor)
        db.session.commit()
        return redirect(url_for("doctors.list"))

    return render_template("doctors/create.html", form=form)


@bp_doctors.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    doctor = Doctor.query.get_or_404(id)
    form = DoctorForm(obj=doctor)

    if form.validate_on_submit():
        doctor.nombre = form.nombre.data
        doctor.especialidad = form.especialidad.data
        db.session.commit()
        return redirect(url_for("doctors.list"))

    return render_template("doctors/create.html", form=form)


@bp_doctors.route("/delete/<int:id>")
def delete(id):
    doctor = Doctor.query.get_or_404(id)
    db.session.delete(doctor)
    db.session.commit()
    return redirect(url_for("doctors.list"))