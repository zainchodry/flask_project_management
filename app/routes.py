from flask import Blueprint, render_template, redirect, url_for, request, flash
from app.models import *
from app.forms import *
from flask_login import login_required, current_user
from app.email_utils import send_email





bp = Blueprint("main", __name__)


@bp.route('/')
def index():
    return render_template('index.html')




@bp.route('/dashboard')
@login_required
def dashboard():
    projects = Project.query.filter_by(user_id=current_user.id).all()
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', projects=projects, tasks=tasks)



@bp.route('/project/new', methods=['GET','POST'])
@login_required
def new_project():
    form = ProjectForm()
    if form.validate_on_submit():
        project = Project(name=form.name.data, description=form.description.data, owner=current_user)
        db.session.add(project)
        db.session.commit()
        flash('Project created!', 'success')
        return redirect(url_for('main.dashboard'))
    return render_template('project.html', form=form)




@bp.route('/task/new', methods=['GET','POST'])
@login_required
def new_task():
    form = TaskForm()
    form.project_id = [(p.id, p.name) for p in Project.query.filter_by(user_id=current_user.id).all()]
    if form.validate_on_submit():
        project_id = request.form.get('project_id')
        task = Task(title=form.title.data, description=form.description.data, status=form.status.data,
                    due_date=form.due_date.data, project_id=project_id, assigned_to=current_user)
        db.session.add(task)
        db.session.commit()
        send_email("New Task Assigned", [current_user.email], f"Task '{task.title}' has been created.")
        flash('Task created!', 'success')
        return redirect(url_for('main.dashboard'))
    projects = Project.query.filter_by(user_id=current_user.id).all()
    return render_template('task.html', form=form, projects=projects)

