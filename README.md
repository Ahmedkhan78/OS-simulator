# README.txtREADME.txtCPU Scheduling Simulator

Features:

1. Handles multiple processes with user-defined Arrival Time, Burst Time, and Priority.
2. Implements CPU Scheduling Algorithms:
   - FCFS (First Come First Serve)
   - SJF (Shortest Job First) - Non-preemptive
   - Priority Scheduling - Non-preemptive
   - Round Robin (RR) with custom time quantum
3. Outputs:
   - Start Time, Completion Time
   - Waiting Time, Turnaround Time
   - Average Waiting Time & Turnaround Time
4. Menu-driven user interface

How to Run:

1. Make sure Python 3 is installed.
2. Open terminal/command prompt in the folder containing cpu_scheduler.py
3. Run:
   python cpu_scheduler.py
4. Follow prompts to enter process data and select algorithm.

Notes:

- Priority: lower value = higher priority
- Round Robin requires a time quantum
