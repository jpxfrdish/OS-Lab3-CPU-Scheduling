
# BCA151 - Operating Systems Lab Activity 3
## Multilevel Queue and Real-Time CPU Scheduling

**Student Name:** Ivan Lindel A. Hayahay
**Course/Section:** BSCA - Blk.186
**Subject:** BCA151 - Operating Systems  

## Introduction

This project implements three CPU scheduling algorithms: Multilevel Queue (MLQ), Rate Monotonic Scheduling (RMS), and Earliest Deadline First (EDF). The programs simulate how processes and periodic tasks are assigned CPU time.

## Objectives

- Understand Multilevel Queue scheduling.
- Implement Round Robin and FCFS scheduling.
- Implement preemptive RMS and EDF scheduling.
- Generate Gantt charts.
- Calculate CPU utilization and deadline compliance.
- Compare the scheduling algorithms.

## Algorithms Implemented

### 1. Multilevel Queue (MLQ)
- Queue 1: Interactive processes using Round Robin.
- Queue 2: Batch processes using First Come, First Served.
- Time quantum: 2 ms.
- Queue 1 has higher priority than Queue 2.

### 2. Rate Monotonic Scheduling (RMS)
- Uses fixed-priority scheduling.
- Tasks with shorter periods have higher priority.
- Simulation duration: 20 ms.

### 3. Earliest Deadline First (EDF)
- Uses dynamic-priority scheduling.
- The task with the earliest absolute deadline runs first.
- Simulation duration: 20 ms.

## Project Structure

```text
OS-Lab3-CPU-Scheduling/
│
├── multilevel_queue/
│   └── mlq.py
│
├── real_time_scheduling/
│   ├── rms.py
│   └── edf.py
│
├── outputs/
│   ├── mlq_output.txt
│   ├── rms_output.txt
│   └── edf_output.txt
│
├── screenshots/
│
└── README.md
```

## Results and Discussion

### Multilevel Queue
The program demonstrates two queues using different scheduling algorithms. Interactive processes receive higher priority than batch processes.

### Rate Monotonic Scheduling
- CPU Utilization: 65%
- RMS Utilization Bound: Approximately 77.98%
- Utilization Test: PASS

### Earliest Deadline First
- CPU Utilization: 65%
- Deadline Misses: 0
- EDF Utilization Test: PASS

## Algorithm Comparison

| Algorithm | Priority Type | Scheduling Method |
|---|---|---|
| MLQ | Fixed queue priority | RR and FCFS |
| RMS | Fixed task priority | Shortest period first |
| EDF | Dynamic task priority | Earliest deadline first |

## Conclusion

This activity demonstrates how different CPU scheduling algorithms manage processes and real-time tasks. MLQ separates processes into different priority queues, while RMS and EDF schedule periodic tasks based on their priorities and deadlines.
