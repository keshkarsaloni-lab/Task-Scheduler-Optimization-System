import csv

from src.task import Task


def load_tasks_from_csv(file_path):

    tasks = []

    with open(file_path, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            task = Task(
                row["task_name"],
                int(row["priority"]),
                int(row["deadline"]),
                int(row["execution_time"]),
                int(row["profit"])
            )

            tasks.append(task)

    return tasks