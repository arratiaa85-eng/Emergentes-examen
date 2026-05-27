from app import db

class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    especialidad = db.Column(db.String(100))

    citas = db.relationship("Appointment", backref="doctor", lazy=True)


class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    telefono = db.Column(db.String(50))

    citas = db.relationship("Appointment", backref="patient", lazy=True)


class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String(20))
    hora = db.Column(db.String(20))

    doctor_id = db.Column(db.Integer, db.ForeignKey("doctor.id"))
    patient_id = db.Column(db.Integer, db.ForeignKey("patient.id"))