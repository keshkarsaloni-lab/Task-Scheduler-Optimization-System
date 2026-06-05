def generate_timeline(scheduled_tasks):

    timeline = []

    current_time = 0

    for task in scheduled_tasks:

        start_time = current_time

        end_time = (
            current_time +
            task.execution_time
        )

        timeline.append(
            (
                task.task_name,
                start_time,
                end_time
            )
        )

        current_time = end_time

    return timeline