from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import DataRequired

class AppointmentForm(FlaskForm):
    fecha = StringField("Fecha", validators=[DataRequired()])
    hora = StringField("Hora", validators=[DataRequired()])

    doctor_id = SelectField("Doctor", coerce=int)
    patient_id = SelectField("Paciente", coerce=int)

    submit = SubmitField("Guardar")