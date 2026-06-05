def calculate_metrics(
    total_tasks,
    valid_tasks_count,
    scheduled_tasks_count,
    missed_tasks_count,
    total_profit
):

    completion_rate = 0
    miss_rate = 0
    average_profit = 0

    if valid_tasks_count > 0:

        completion_rate = (
            scheduled_tasks_count /
            valid_tasks_count
        ) * 100

        miss_rate = (
            missed_tasks_count /
            valid_tasks_count
        ) * 100

    if scheduled_tasks_count > 0:

        average_profit = (
            total_profit /
            scheduled_tasks_count
        )

    metrics = {

        "total_tasks": total_tasks,

        "valid_tasks": valid_tasks_count,

        "scheduled_tasks": scheduled_tasks_count,

        "missed_tasks": missed_tasks_count,

        "completion_rate": round(
            completion_rate,
            2
        ),

        "miss_rate": round(
            miss_rate,
            2
        ),

        "total_profit": total_profit,

        "average_profit": round(
            average_profit,
            2
        )
    }

    return metrics