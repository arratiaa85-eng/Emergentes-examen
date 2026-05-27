from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

class DoctorForm(FlaskForm):
    nombre = StringField("Nombre", validators=[DataRequired()])
    especialidad = StringField("Especialidad", validators=[DataRequired()])
    submit = SubmitField("Guardar")