import heapq


def build_priority_queue(tasks):

    heap = []

    for task in tasks:

        heapq.heappush(
            heap,
            (
                -task.priority,
                task.deadline,
                task
            )
        )

    return heap


def get_next_task(heap):

    if not heap:
        return None

    return heapq.heappop(heap)[2]