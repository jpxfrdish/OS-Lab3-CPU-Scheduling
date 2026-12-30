
tasks = [
    {"id": "T1", "execution": 1, "period": 4, "deadline": 4},
    {"id": "T2", "execution": 1, "period": 5, "deadline": 5},
    {"id": "T3", "execution": 2, "period": 10, "deadline": 10}
]

SIMULATION_TIME = 20

jobs = []

for task in tasks:
    release = 0
    while release < SIMULATION_TIME:
        jobs.append({
            "id": task["id"],
            "release": release,
            "deadline": release + task["deadline"],
            "remaining": task["execution"]
        })
        release += task["period"]

gantt = []
completed = []

for time in range(SIMULATION_TIME):
    available = [
        job for job in jobs
        if job["release"] <= time and job["remaining"] > 0
    ]

    if available:
        current = min(
            available,
            key=lambda job: (
                job["deadline"],
                job["release"],
                job["id"]
            )
        )

        if gantt and gantt[-1][2] == current["id"]:
            gantt[-1] = (gantt[-1][0], time + 1, current["id"])
        else:
            gantt.append((time, time + 1, current["id"]))

        current["remaining"] -= 1

        if current["remaining"] == 0:
            completed.append(current)
    else:
        if gantt and gantt[-1][2] == "IDLE":
            gantt[-1] = (gantt[-1][0], time + 1, "IDLE")
        else:
            gantt.append((time, time + 1, "IDLE"))

print("EARLIEST DEADLINE FIRST (EDF) SCHEDULING")
print("\nGantt Chart:")

for start, end, process in gantt:
    print(f"| {process} ({start}-{end}) ", end="")
print("|")

print("\nTask Instance Results:")

missed = 0

for job in jobs:
    if job["remaining"] == 0:
        status = "MET"
    elif job["deadline"] <= SIMULATION_TIME:
        status = "MISSED"
        missed += 1
    else:
        status = "PENDING"

    print(
        f"{job['id']} | Release: {job['release']} | "
        f"Deadline: {job['deadline']} | Status: {status}"
    )

total_execution = sum(task["execution"] for task in tasks)
total_utilization = sum(
    task["execution"] / task["period"] for task in tasks
) * 100

print(f"\nCPU Utilization: {total_utilization:.2f}%")
print(f"Deadline Misses: {missed}")
print("EDF Utilization Test:", "PASS" if total_utilization <= 100 else "FAIL")
