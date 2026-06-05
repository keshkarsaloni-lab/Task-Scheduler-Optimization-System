def validate_task(task):

    if task.task_name.strip() == "":
        print("Invalid Task Name")
        return False

    if task.priority <= 0:
        print("Invalid Priority")
        return False

    if task.deadline <= 0:
        print("Invalid Deadline")
        return False

    if task.execution_time <= 0:
        print("Invalid Execution Time")
        return False

    if task.profit <= 0:
        print("Invalid Profit")
        return False

    return True