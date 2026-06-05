import csv


def generate_csv_report(
    scheduled_tasks
):

    output_file = (
        "reports/"
        "schedule_report.csv"
    )

    with open(
        output_file,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Task Name",
                "Priority",
                "Deadline",
                "Execution Time",
                "Profit"
            ]
        )

        for task in scheduled_tasks:

            writer.writerow(
                [
                    task.task_name,
                    task.priority,
                    task.deadline,
                    task.execution_time,
                    task.profit
                ]
            )

    return output_file