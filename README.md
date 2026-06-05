## 🚀 Task Scheduler Optimization System

---

A Data Structures and Algorithms (DSA) project that optimizes task execution using Priority Queues (Heap) and Greedy Scheduling Algorithms to maximize profit, reduce missed deadlines, and improve scheduling efficiency.

---

## 📌 Project Overview

Task scheduling is a critical problem in modern computing systems. Operating systems, cloud platforms, project management tools, and workflow automation systems must determine the most efficient order for executing tasks while considering constraints such as priorities, deadlines, execution time, and resource availability.

This project simulates a real-world task scheduling environment where tasks are evaluated, prioritized, and scheduled to generate an optimized execution plan.

The system demonstrates how classical DSA concepts can be applied to solve practical optimization problems.

---

## 🎯 Problem Statement

Organizations often manage multiple tasks simultaneously. When tasks are executed without an optimized scheduling strategy:

- Important tasks may miss deadlines.
- Resource utilization decreases.
- Productivity is reduced.
- Business value and profit can be lost.

The objective of this project is to create an optimized scheduler that:

- Prioritizes high-value tasks.
- Meets deadlines whenever possible.
- Maximizes total profit.
- Minimizes missed tasks.

---

## 🧠 DSA Concepts Implemented

Concept| Purpose
Sorting| Arrange tasks by deadline and priority
Priority Queue| Efficient task selection
Heap Data Structure| Fast retrieval of highest-priority tasks
Greedy Algorithm| Optimize scheduling decisions
Lists & Arrays| Store and manage task data
File Handling| Read CSV input and generate reports

---

## ⚙️ System Workflow

Task Input (CSV)
        ↓
Task Validation
        ↓
Sorting by Deadline & Priority
        ↓
Priority Queue (Heap)
        ↓
Greedy Scheduling
        ↓
Optimized Task Selection
        ↓
Timeline Generation
        ↓
Performance Analysis
        ↓
TXT & CSV Reports

---

## ✨ Key Features

- CSV-based task input system
- Task validation and error checking
- Deadline-aware scheduling
- Heap-based Priority Queue implementation
- Greedy scheduling optimization
- Missed deadline detection
- Profit maximization
- Execution timeline generation
- Performance metrics calculation
- TXT report generation
- CSV report generation
- Modular and beginner-friendly code structure

---

```

## 📂 Project Structure

Task-Scheduler-Optimization-System/

data/
├── tasks.csv

reports/
├── schedule_report.txt
├── schedule_report.csv

docs/
├── validation_results.png
├── sorted_tasks.png
├── heap_execution_order.png
├── scheduled_tasks.png
├── missed_tasks.png
├── execution_timeline.png
├── performance_report.png

src/
├── task.py
├── validator.py
├── sorter.py
├── priority_queue.py
├── scheduler.py
├── timeline.py
├── performance.py
├── report_generator.py
├── csv_loader.py
├── csv_report.py
├── menu.py

main.py
README.md
requirements.txt

```

---

## 🚀 How to Run

Clone Repository

git clone https://github.com/keshkarsaloni-lab/Task-Scheduler-Optimization-System.git
cd Task-Scheduler-Optimization-System

Run Project

python main.py

Menu Options

1. Load Tasks From CSV
2. Run Scheduler
3. Exit

---

# 📊 Sample Input

task_name,priority,deadline,execution_time,profit
Database Design,9,5,2,100
API Development,8,3,1,80
Security Module,10,3,2,120
Testing,6,4,2,50

---

# 📈 Sample Results

Scheduled Tasks

Security Module
Database Design

Missed Tasks

API Development
Testing

Total Profit

220

Execution Timeline

Time 0 - 2  → Security Module
Time 2 - 4  → Database Design

---

## 📸 Project Screenshots

### Menu - Load Tasks
![Menu Load Tasks](docs/screenshots/menu_load_tasks.png)

### Scheduler Start
![Scheduler Start](docs/screenshots/scheduler_start.png)

### Task Validation Results
![Validation Results](docs/screenshots/validation_results.png)

### Sorted Tasks
![Sorted Tasks](docs/screenshots/sorted_tasks.png)

### Heap Execution Order
![Heap Execution Order](docs/screenshots/heap_execution_order.png)

### Scheduled Tasks
![Scheduled Tasks](docs/screenshots/scheduled_tasks.png)

### Missed Tasks
![Missed Tasks](docs/screenshots/missed_tasks.png)

### Total Profit
![Total Profit](docs/screenshots/total_profit.png)

### Execution Timeline
![Execution Timeline](docs/screenshots/execution_timeline.png)

### Performance Report
![Performance Report](docs/screenshots/performance_report.png)

### Generated Report
![Generated Report](docs/screenshots/generated_report.png)

---

## 🎥 Project Demonstration

[▶ Watch Project Demo Video](docs/Task_Scheduler_Optimization_System.mp4)

---

# 📄 Generated Reports

TXT Report

reports/schedule_report.txt

Contains:

- Scheduled Tasks
- Missed Tasks
- Timeline
- Performance Metrics

CSV Report

reports/schedule_report.csv

Contains task execution details in structured format.

---

## 🌍 Real-World Applications

- Operating System Process Scheduling
- Cloud Computing Job Scheduling
- Backend Task Processing Systems
- Project Management Platforms
- Workflow Automation Systems
- Manufacturing Production Planning
- Resource Optimization Systems

---

## 🎓 Learning Outcomes

Through this project, the following concepts were implemented and understood:

- Heap Data Structure
- Priority Queue Operations
- Greedy Algorithms
- Scheduling Optimization
- Performance Analysis
- CSV Processing
- File Handling
- Modular Software Design
- GitHub Project Development
- Real-World DSA Applications

---

## 🔮 Future Enhancements

- GUI Dashboard
- Web-Based Scheduler
- Dynamic Task Updates
- Multi-Core Scheduling Support
- Database Integration
- Gantt Chart Visualization
- AI-Based Priority Prediction

---

## 👩‍💻 Author

Saloni Keshkar

---