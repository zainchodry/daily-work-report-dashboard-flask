from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.models import *
from app.forms import *
from flask_login import login_required, current_user



main = Blueprint("main", __name__)


@main.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        reports = Report.query.all()
    else:
        reports = Report.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', reports=reports)

@main.route('/add_report', methods=['GET', 'POST'])
@login_required
def add_report():
    form = ReportForm()
    if form.validate_on_submit():
        report = Report(
            date=form.date.data,
            project_name=form.project_name.data,
            hours_worked=form.hours_worked.data,
            description=form.description.data,
            user_id=current_user.id
        )
        db.session.add(report)
        db.session.commit()
        flash('Report submitted successfully.', 'success')
        return redirect(url_for('main.dashboard'))
    return render_template('report_form.html', form=form)

@main.route('/view_reports')
@login_required
def view_reports():
    reports = Report.query.filter_by(user_id=current_user.id).all()
    return render_template('view_reports.html', reports=reports)