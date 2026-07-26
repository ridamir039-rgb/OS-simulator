# Operating System Simulator

A Python-based desktop application for visualizing and understanding core Operating System concepts: **CPU Scheduling** and **Memory Management (Page Replacement)** — through an interactive GUI with real-time Gantt charts and memory state visualizations.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange.svg)
![License](https://img.shields.io/badge/License-Educational-green.svg)

## Overview

This project was developed as a semester project for the **Operating Systems** course (BSCS Program). It simulates CPU scheduling algorithms and memory management (demand paging) techniques to help students visualize how an OS manages processes and memory.

## Features

### CPU Scheduling Module
- **First Come First Serve (FCFS)**
- **Shortest Job First (SJF)** — Non-preemptive
- **Round Robin (RR)** — with configurable time quantum
- Dynamic process creation (PID, arrival time, burst time, priority)
- Real-time Gantt chart visualization
- Automatic calculation of Waiting Time & Turnaround Time (with averages)

### Memory Management Module
- **FIFO (First-In-First-Out)** page replacement
- **LRU (Least Recently Used)** page replacement
- Configurable number of memory frames
- Custom page reference strings
- Step-by-step memory state visualization
- Page fault tracking and hit/fault rate statistics

### UI
- Modern interface with high-contrast visuals
- Interactive charts powered by Matplotlib
- Clean, card-based layout with tabbed navigation


## Tech Stack

- **Language:** Python 3.7+
- **GUI:** Tkinter
- **Visualization:** Matplotlib
- **Data handling:** NumPy

## Installation

### Prerequisites
- Python 3.7 or higher installed
- pip package manager

### Steps

1. Clone the repository
```bash
git clone https://github.com/your-username/os-simulator.git
cd os-simulator
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Run the application
```bash
python os_simulator_black.py
```

## Usage

### CPU Scheduling
1. Go to the **CPU Scheduling** tab
2. Enter Process ID, Arrival Time, Burst Time, and Priority
3. Click **Add Process** (repeat for multiple processes)
4. Select an algorithm (FCFS / SJF / Round Robin)
5. Click **Run Simulation** to view the Gantt chart and metrics

### Memory Management
1. Go to the **Memory Management** tab
2. Set the number of memory frames
3. Enter a comma-separated page reference string (e.g., `7,0,1,2,0,3,0,4,2,3,0,3,2`)
4. Select an algorithm (FIFO / LRU)
5. Click **Run Simulation** to view the memory state and page fault statistics

## Project Structure
os-simulator/
│
├── os_simulator_black.py # Main application file
├── requirements.txt # Python dependencies
├── README.md # Project documentation
└── screenshots/ # (optional) UI screenshots
## Concepts Demonstrated

| Concept | Implementation |
|---|---|
| Process Scheduling | FCFS, SJF, Round Robin |
| Performance Metrics | Waiting Time, Turnaround Time |
| Virtual Memory | Demand Paging Simulation |
| Page Replacement | FIFO, LRU Algorithms |
| Page Faults | Real-time tracking & visualization |

## Learning Outcomes

- Practical understanding of CPU scheduling algorithm behavior
- Performance comparison between scheduling strategies
- Visualization of virtual memory and page replacement mechanisms
- Hands-on experience with Python GUI development

---

If you found this project helpful, consider giving it a star!
