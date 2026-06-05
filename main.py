from src.csv_loader import load_tasks_from_csv
from src.menu import display_menu
from src.csv_report import generate_csv_report

from src.validator import validate_task
from src.sorter import sort_tasks
from src.priority_queue import (
    build_priority_queue,
    get_next_task
)
from src.scheduler import schedule_tasks
from src.timeline import generate_timeline
from src.performance import calculate_metrics
from src.report_generator import generate_report


# ==========================
# MENU SECTION
# ==========================

tasks = []

while True:

    choice = display_menu()

    if choice == "1":

        tasks = load_tasks_from_csv(
            "data/tasks.csv"
        )

        print(
            f"\n{len(tasks)} Tasks Loaded Successfully"
        )

    elif choice == "2":

        if not tasks:

            print(
                "\nPlease Load Tasks First."
            )

            continue

        print(
            "\nRunning Scheduler..."
        )

        break

    elif choice == "4":

        print(
            "\nExiting Program..."
        )

        exit()

    else:

        print(
            "\nInvalid Choice"
        )


# ==========================
# TASK VALIDATION
# ==========================

valid_tasks = []

print("\n")
print("=" * 40)
print("TASK VALIDATION RESULTS")
print("=" * 40)

for task in tasks:

    print(
        f"\nChecking: {task.task_name}"
    )

    if validate_task(task):

        print("✓ Valid Task")

        valid_tasks.append(task)

    else:

        print("✗ Invalid Task")


# ==========================
# SORT TASKS
# ==========================

sorted_tasks = sort_tasks(
    valid_tasks
)

print("\n")
print("=" * 40)
print("SORTED TASKS")
print("=" * 40)

for task in sorted_tasks:

    print(
        f"{task.task_name} | "
        f"Priority: {task.priority} | "
        f"Deadline: {task.deadline} | "
        f"Execution Time: {task.execution_time} | "
        f"Profit: {task.profit}"
    )


# ==========================
# PRIORITY QUEUE
# ==========================

temp_heap = build_priority_queue(
    sorted_tasks
)

print("\n")
print("=" * 40)
print("HEAP EXECUTION ORDER")
print("=" * 40)

while temp_heap:

    task = get_next_task(
        temp_heap
    )

    print(
        f"{task.task_name} | "
        f"Priority: {task.priority}"
    )


# ==========================
# SCHEDULING
# ==========================

priority_heap = build_priority_queue(
    sorted_tasks
)

scheduled_tasks, missed_tasks, total_profit = schedule_tasks(
    priority_heap,
    get_next_task
)


# ==========================
# SCHEDULED TASKS
# ==========================

print("\n")
print("=" * 40)
print("SCHEDULED TASKS")
print("=" * 40)

for task in scheduled_tasks:

    print(
        f"{task.task_name} | "
        f"Deadline: {task.deadline} | "
        f"Profit: {task.profit}"
    )


# ==========================
# MISSED TASKS
# ==========================

print("\n")
print("=" * 40)
print("MISSED TASKS")
print("=" * 40)

if missed_tasks:

    for task in missed_tasks:

        print(
            task.task_name
        )

else:

    print(
        "No Missed Tasks"
    )


# ==========================
# TOTAL PROFIT
# ==========================

print("\n")
print("=" * 40)
print("TOTAL PROFIT")
print("=" * 40)

print(total_profit)


# ==========================
# TIMELINE
# ==========================

timeline = generate_timeline(
    scheduled_tasks
)

print("\n")
print("=" * 40)
print("EXECUTION TIMELINE")
print("=" * 40)

for (
    task_name,
    start_time,
    end_time
) in timeline:

    print(
        f"Time {start_time}"
        f" - "
        f"{end_time}"
        f" --> "
        f"{task_name}"
    )


# ==========================
# PERFORMANCE METRICS
# ==========================

metrics = calculate_metrics(
    total_tasks=len(tasks),
    valid_tasks_count=len(
        valid_tasks
    ),
    scheduled_tasks_count=len(
        scheduled_tasks
    ),
    missed_tasks_count=len(
        missed_tasks
    ),
    total_profit=total_profit
)

print("\n")
print("=" * 40)
print("PERFORMANCE REPORT")
print("=" * 40)

for key, value in metrics.items():

    print(
        f"{key} : {value}"
    )


# ==========================
# TXT REPORT
# ==========================

report_path = generate_report(
    scheduled_tasks,
    missed_tasks,
    timeline,
    metrics
)


# ==========================
# CSV REPORT
# ==========================

csv_path = generate_csv_report(
    scheduled_tasks
)


# ==========================
# FINAL REPORT INFO
# ==========================

print("\n")
print("=" * 40)
print("REPORTS GENERATED")
print("=" * 40)

print(
    f"TXT Report : {report_path}"
)

print(
    f"CSV Report : {csv_path}"
)