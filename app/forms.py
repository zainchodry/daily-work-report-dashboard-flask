from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, PasswordField, EmailField, SubmitField, DateField, TextAreaField
from wtforms.validators import Length, DataRequired, EqualTo, ValidationError, InputRequired
from app.models import User
import datetime



class RegisterForm(FlaskForm):
    username = StringField('Full-Name', validators=[DataRequired()])
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm-Password', validators=[DataRequired(), EqualTo('password', message='Password Must Be Same')])

    submit = SubmitField('Register')


    def validate_username(self, username):
        existing = User.query.filter_by(username = username.data).first()
        if existing:
            raise ValidationError("Username Already Exists")
        

class LoginForm(FlaskForm):
    email = EmailField(validators=[DataRequired()], render_kw={"placeholder": "Email"})
    password = PasswordField(validators=[InputRequired(), Length(min=4, max=20)], render_kw={"placeholder": "Password"})
    submit = SubmitField("Login")



class ReportForm(FlaskForm):
    date = DateField('Date', default=datetime.date.today)
    project_name = StringField('Project Name', validators=[InputRequired()])
    hours_worked = IntegerField('Hours Worked', validators=[InputRequired()])
    description = TextAreaField('Work Description', validators=[InputRequired()])
    submit = SubmitField('Submit Report')


