from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import Task
from app import db
from flask import jsonify
from app.analytics import task_analytics
from app import socketio

main = Blueprint('main', __name__)


@main.route('/')
def home():
    return redirect(url_for('auth.login'))

@main.route('/dashboard')
@login_required
def dashboard():

    tasks = Task.query.filter_by(user_id=current_user.id).all()

    analytics = task_analytics(current_user.id)

    return render_template(
        'dashboard.html',
        tasks=tasks,
        analytics=analytics
    )

@main.route('/add_task', methods=['POST'])
@login_required
def add_task():

    title = request.form.get('title')
    description = request.form.get('description')
    priority = request.form.get('priority')
    status = request.form.get('status')

    task = Task(
        title=title,
        description=description,
        priority=priority,
        status=status,
        user_id=current_user.id
    )

    db.session.add(task)
    db.session.commit()
    socketio.emit(
        'task_notification',
        {
            'message': f'New Task Added: {title}'
        }
    )

    flash('Task Added Successfully')

    return redirect(url_for('main.dashboard'))


@main.route('/delete_task/<int:id>')
@login_required
def delete_task(id):

    task = Task.query.get_or_404(id)

    db.session.delete(task)
    db.session.commit()

    flash('Task Deleted Successfully')

    return redirect(url_for('main.dashboard'))

@main.route('/update_task/<int:id>', methods=['POST'])
@login_required
def update_task(id):

    task = Task.query.get_or_404(id)

    task.status = request.form.get('status')

    db.session.commit()

    flash('Task Updated Successfully')

    return redirect(url_for('main.dashboard'))

# GET ALL TASKS API

@main.route('/api/tasks', methods=['GET'])
@login_required
def get_tasks():

    tasks = Task.query.filter_by(user_id=current_user.id).all()

    task_list = []

    for task in tasks:

        task_data = {
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'priority': task.priority,
            'status': task.status,
            'created_date': task.created_date
        }

        task_list.append(task_data)

    return jsonify(task_list)


# ADD TASK API

@main.route('/api/add_task', methods=['POST'])
@login_required
def api_add_task():

    data = request.get_json()

    task = Task(
        title=data['title'],
        description=data['description'],
        priority=data['priority'],
        status=data['status'],
        user_id=current_user.id
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        'message': 'Task Added Successfully'
    })


# UPDATE TASK API

@main.route('/api/update_task/<int:id>', methods=['PUT'])
@login_required
def api_update_task(id):

    task = Task.query.get_or_404(id)

    data = request.get_json()

    task.status = data['status']

    db.session.commit()

    return jsonify({
        'message': 'Task Updated Successfully'
    })


# DELETE TASK API

@main.route('/api/delete_task/<int:id>', methods=['DELETE'])
@login_required
def api_delete_task(id):

    task = Task.query.get_or_404(id)

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        'message': 'Task Deleted Successfully'
    })