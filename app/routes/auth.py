from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.models import *
from app.forms import *
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required



auth = Blueprint("auth", __name__)


@auth.route("/", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    
    if form.validate_on_submit():  # This already checks for POST and valid data
        # Check if email already exists
        if User.query.filter_by(email=form.email.data).first():
            flash("Email already exists", "danger")
            return redirect(url_for("auth.register"))

        # Enforce Gmail-only rule
        if not form.email.data.lower().endswith("@gmail.com"):
            flash("Email must end with @gmail.com", "danger")
            return redirect(url_for("auth.register"))

        # Password match check
        if form.password.data != form.confirm_password.data:
            flash("Passwords do not match", "danger")
            return redirect(url_for("auth.register"))

        # Hash password and save user
        hash_password = generate_password_hash(form.password.data)
        user = User(
            username=form.username.data.strip(),
            email=form.email.data.strip().lower(),
            password=hash_password,
        )
        db.session.add(user)
        db.session.commit()

        flash("Account created successfully!", "success")
        return redirect(url_for("auth.login"))

    elif request.method == "POST":
        # If form didn’t validate, show generic message
        flash("Please correct the highlighted errors.", "danger")

    return render_template("register.html", form=form)




@auth.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for('main.dashboard'))
        flash('Invalid credentials.', 'danger')
    return render_template('login.html', form=form)



@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You are logged out.', 'info')
    return redirect(url_for('auth.login'))