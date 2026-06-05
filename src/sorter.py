def sort_tasks(tasks):

    tasks.sort(
        key=lambda task: (
            task.deadline,
            -task.priority
        )
    )

    return tasks