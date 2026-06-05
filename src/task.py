class Task:

    def __init__(
        self,
        task_name,
        priority,
        deadline,
        execution_time,
        profit
    ):

        self.task_name = task_name
        self.priority = priority
        self.deadline = deadline
        self.execution_time = execution_time
        self.profit = profit

    def display(self):

        print("\nTask Information")
        print("---------------------")
        print("Name :", self.task_name)
        print("Priority :", self.priority)
        print("Deadline :", self.deadline)
        print("Execution Time :", self.execution_time)
        print("Profit :", self.profit)