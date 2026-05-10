import pandas as pd
import numpy as np

from app.models import Task


def task_analytics(user_id):

    tasks = Task.query.filter_by(user_id=user_id).all()

    task_data = []

    for task in tasks:

        task_data.append({

            'title': task.title,
            'status': task.status

        })

    # HANDLE EMPTY TASK LIST

    if len(task_data) == 0:

        return {

            'total_tasks': 0,
            'completed_tasks': 0,
            'pending_tasks': 0,
            'completion_percentage': 0

        }

    df = pd.DataFrame(task_data)

    total_tasks = len(df)

    completed_tasks = len(
        df[df['status'] == 'Completed']
    )

    pending_tasks = len(
        df[df['status'] == 'Pending']
    )

    completion_percentage = np.round(
        (completed_tasks / total_tasks) * 100,
        2
    )

    return {

        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'completion_percentage': completion_percentage

    }