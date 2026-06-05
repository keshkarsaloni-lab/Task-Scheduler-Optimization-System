def schedule_tasks(heap, get_next_task):

    scheduled_tasks = []
    missed_tasks = []

    current_time = 0
    total_profit = 0

    while heap:

        task = get_next_task(heap)

        if (
            current_time +
            task.execution_time
            <=
            task.deadline
        ):

            scheduled_tasks.append(task)

            current_time += task.execution_time

            total_profit += task.profit

        else:

            missed_tasks.append(task)

    return (
        scheduled_tasks,
        missed_tasks,
        total_profit
    )