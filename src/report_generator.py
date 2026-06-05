def generate_report(
    scheduled_tasks,
    missed_tasks,
    timeline,
    metrics
):

    report_file = (
        "reports/"
        "schedule_report.txt"
    )

    with open(
        report_file,
        "w"
    ) as file:

        file.write(
            "TASK SCHEDULER OPTIMIZATION REPORT\n"
        )

        file.write(
            "=" * 50 + "\n\n"
        )

        # Scheduled Tasks

        file.write(
            "SCHEDULED TASKS\n"
        )

        file.write(
            "-" * 30 + "\n"
        )

        for task in scheduled_tasks:

            file.write(
                f"{task.task_name}\n"
            )

        file.write("\n")

        # Missed Tasks

        file.write(
            "MISSED TASKS\n"
        )

        file.write(
            "-" * 30 + "\n"
        )

        if missed_tasks:

            for task in missed_tasks:

                file.write(
                    f"{task.task_name}\n"
                )

        else:

            file.write(
                "No Missed Tasks\n"
            )

        file.write("\n")

        # Timeline

        file.write(
            "EXECUTION TIMELINE\n"
        )

        file.write(
            "-" * 30 + "\n"
        )

        for (
            task_name,
            start,
            end
        ) in timeline:

            file.write(
                f"{start} - {end} : "
                f"{task_name}\n"
            )

        file.write("\n")

        # Performance Report

        file.write(
            "PERFORMANCE REPORT\n"
        )

        file.write(
            "-" * 30 + "\n"
        )

        for key, value in metrics.items():

            file.write(
                f"{key} : {value}\n"
            )

    return report_file