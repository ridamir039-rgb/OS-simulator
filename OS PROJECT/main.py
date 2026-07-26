
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
from collections import deque
from datetime import datetime
#CPU SCHEDULING
class Process:
    def __init__(self, pid, arrival_time, burst_time, priority=0):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.priority = priority
        self.completion_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0
        self.start_time = -1

class CPUScheduler:
    def __init__(self):
        self.processes = []
        self.gantt_data = []

    def add_process(self, pid, arrival_time, burst_time, priority=0):
        process = Process(pid, arrival_time, burst_time, priority)
        self.processes.append(process)

    def clear_processes(self):
        self.processes = []
        self.gantt_data = []

    def fcfs(self):
        if not self.processes:
            return [], []

        # Sort by arrival time
        processes = sorted(self.processes, key=lambda x: x.arrival_time)
        current_time = 0
        gantt_chart = []

        for process in processes:
            if current_time < process.arrival_time:
                # Idle time
                gantt_chart.append(('Idle', current_time, process.arrival_time))
                current_time = process.arrival_time

            process.start_time = current_time
            process.completion_time = current_time + process.burst_time
            process.turnaround_time = process.completion_time - process.arrival_time
            process.waiting_time = process.turnaround_time - process.burst_time

            gantt_chart.append((process.pid, current_time, process.completion_time))
            current_time = process.completion_time

        return processes, gantt_chart

    def sjf(self):
        #Shortest Job First (Non-Preemptive) Scheduling
        if not self.processes:
            return [], []

        processes = [p for p in self.processes]
        completed = []
        gantt_chart = []
        current_time = 0

        while processes:
            # Get available processes
            available = [p for p in processes if p.arrival_time <= current_time]

            if not available:
                # Jump to next arrival
                next_arrival = min(p.arrival_time for p in processes)
                gantt_chart.append(('Idle', current_time, next_arrival))
                current_time = next_arrival
                continue

            # Select shortest job
            shortest = min(available, key=lambda x: x.burst_time)

            shortest.start_time = current_time
            shortest.completion_time = current_time + shortest.burst_time
            shortest.turnaround_time = shortest.completion_time - shortest.arrival_time
            shortest.waiting_time = shortest.turnaround_time - shortest.burst_time

            gantt_chart.append((shortest.pid, current_time, shortest.completion_time))
            current_time = shortest.completion_time

            processes.remove(shortest)
            completed.append(shortest)

        return completed, gantt_chart

    def round_robin(self, quantum=2):
        #Round Robin Scheduling
        if not self.processes:
            return [], []

        processes = sorted(self.processes, key=lambda x: x.arrival_time)
        ready_queue = deque()
        gantt_chart = []
        current_time = 0
        completed = []
        process_index = 0

        # Reset remaining time
        for p in processes:
            p.remaining_time = p.burst_time
            p.start_time = -1

        while len(completed) < len(processes):
            # Add newly arrived processes to ready queue
            while process_index < len(processes) and processes[process_index].arrival_time <= current_time:
                ready_queue.append(processes[process_index])
                process_index += 1

            if not ready_queue:
                # Idle time
                if process_index < len(processes):
                    next_arrival = processes[process_index].arrival_time
                    gantt_chart.append(('Idle', current_time, next_arrival))
                    current_time = next_arrival
                continue

            current_process = ready_queue.popleft()

            if current_process.start_time == -1:
                current_process.start_time = current_time

            # Execute for quantum time or remaining time
            execution_time = min(quantum, current_process.remaining_time)
            gantt_chart.append((current_process.pid, current_time, current_time + execution_time))

            current_time += execution_time
            current_process.remaining_time -= execution_time

            # Add newly arrived processes
            while process_index < len(processes) and processes[process_index].arrival_time <= current_time:
                ready_queue.append(processes[process_index])
                process_index += 1

            if current_process.remaining_time > 0:
                ready_queue.append(current_process)
            else:
                current_process.completion_time = current_time
                current_process.turnaround_time = current_process.completion_time - current_process.arrival_time
                current_process.waiting_time = current_process.turnaround_time - current_process.burst_time
                completed.append(current_process)

        return completed, gantt_chart

class MemoryManager:
    #Handles Memory Management with Page Replacement Algorithms

    def __init__(self, num_frames):
        self.num_frames = num_frames
        self.frames = []
        self.page_faults = 0
        self.history = []

    def fifo(self, page_reference_string):
        #FIFO PAGE REPLACEMENT
        self.frames = []
        self.page_faults = 0
        self.history = []

        for page in page_reference_string:
            if page not in self.frames:
                self.page_faults += 1
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                else:
                    self.frames.pop(0)  # Remove first (oldest)
                    self.frames.append(page)
                fault = True
            else:
                fault = True

            self.history.append({
                'page': page,
                'frames': self.frames.copy(),
                'fault': fault if page not in [f for f in self.frames[:-1]] or len(
                    self.frames) == 1 else fault and self.page_faults > len([h for h in self.history if h['fault']])
            })

        # Recalculate faults correctly
        self.page_faults = 0
        self.frames = []
        final_history = []

        for page in page_reference_string:
            is_fault = page not in self.frames

            if is_fault:
                self.page_faults += 1
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                else:
                    self.frames.pop(0)
                    self.frames.append(page)

            final_history.append({
                'page': page,
                'frames': self.frames.copy(),
                'fault': is_fault
            })

        self.history = final_history
        return self.page_faults, self.history

    def lru(self, page_reference_string):
        """LRU Page Replacement Algorithm"""
        self.frames = []
        self.page_faults = 0
        self.history = []
        page_usage = {}

        for i, page in enumerate(page_reference_string):
            is_fault = page not in self.frames

            if is_fault:
                self.page_faults += 1
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                else:
                    # Find least recently used page
                    lru_page = min(self.frames, key=lambda x: page_usage.get(x, -1))
                    self.frames.remove(lru_page)
                    self.frames.append(page)

            page_usage[page] = i

            self.history.append({
                'page': page,
                'frames': self.frames.copy(),
                'fault': is_fault
            })

        return self.page_faults, self.history

class OSSimulatorGUI:
    """Main GUI for OS Simulator"""

    def __init__(self, root):
        self.root = root
        self.root.title("Operating System Simulator")
        self.root.geometry("1200x800")

        # Initialize schedulers
        self.cpu_scheduler = CPUScheduler()
        self.memory_manager = None

        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Create tabs
        self.cpu_tab = ttk.Frame(self.notebook)
        self.memory_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.cpu_tab, text='CPU Scheduling')
        self.notebook.add(self.memory_tab, text='Memory Management')

        # Setup CPU Scheduling Tab
        self.setup_cpu_tab()

        # Setup Memory Management Tab
        self.setup_memory_tab()

    def setup_cpu_tab(self):
        """Setup CPU Scheduling Tab"""
        # Left panel for input
        left_frame = ttk.Frame(self.cpu_tab)
        left_frame.pack(side='left', fill='both', padx=10, pady=10)

        ttk.Label(left_frame, text="CPU Scheduling Simulator", font=('Arial', 14, 'bold')).pack(pady=10)

        # Process input frame
        input_frame = ttk.LabelFrame(left_frame, text="Add Process", padding=10)
        input_frame.pack(fill='x', pady=5)

        ttk.Label(input_frame, text="Process ID:").grid(row=0, column=0, sticky='w', pady=2)
        self.pid_entry = ttk.Entry(input_frame, width=15)
        self.pid_entry.grid(row=0, column=1, pady=2)

        ttk.Label(input_frame, text="Arrival Time:").grid(row=1, column=0, sticky='w', pady=2)
        self.arrival_entry = ttk.Entry(input_frame, width=15)
        self.arrival_entry.grid(row=1, column=1, pady=2)

        ttk.Label(input_frame, text="Burst Time:").grid(row=2, column=0, sticky='w', pady=2)
        self.burst_entry = ttk.Entry(input_frame, width=15)
        self.burst_entry.grid(row=2, column=1, pady=2)

        ttk.Label(input_frame, text="Priority:").grid(row=3, column=0, sticky='w', pady=2)
        self.priority_entry = ttk.Entry(input_frame, width=15)
        self.priority_entry.grid(row=3, column=1, pady=2)
        self.priority_entry.insert(0, "0")

        ttk.Button(input_frame, text="Add Process", command=self.add_process).grid(row=4, column=0, columnspan=2,
                                                                                   pady=10)
        # Algorithm selection
        algo_frame = ttk.LabelFrame(left_frame, text="Select Algorithm", padding=10)
        algo_frame.pack(fill='x', pady=5)

        self.algo_var = tk.StringVar(value="FCFS")
        ttk.Radiobutton(algo_frame, text="FCFS", variable=self.algo_var, value="FCFS").pack(anchor='w')
        ttk.Radiobutton(algo_frame, text="SJF", variable=self.algo_var, value="SJF").pack(anchor='w')
        ttk.Radiobutton(algo_frame, text="Round Robin", variable=self.algo_var, value="RR").pack(anchor='w')

        ttk.Label(algo_frame, text="Quantum (for RR):").pack(anchor='w', pady=(5, 0))
        self.quantum_entry = ttk.Entry(algo_frame, width=15)
        self.quantum_entry.pack(anchor='w')
        self.quantum_entry.insert(0, "2")

        # Buttons
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(fill='x', pady=10)

        ttk.Button(button_frame, text="Run Simulation", command=self.run_cpu_simulation).pack(fill='x', pady=2)
        ttk.Button(button_frame, text="Clear Processes", command=self.clear_cpu).pack(fill='x', pady=2)

        # Process list
        list_frame = ttk.LabelFrame(left_frame, text="Current Processes", padding=10)
        list_frame.pack(fill='both', expand=True, pady=5)

        self.process_list = scrolledtext.ScrolledText(list_frame, height=10, width=30)
        self.process_list.pack(fill='both', expand=True)

        # Right panel for results
        right_frame = ttk.Frame(self.cpu_tab)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)

        # Results display
        results_frame = ttk.LabelFrame(right_frame, text="Results", padding=10)
        results_frame.pack(fill='both', expand=True)

        self.cpu_results = scrolledtext.ScrolledText(results_frame, height=10, width=60)
        self.cpu_results.pack(fill='x', pady=5)

        # Gantt chart display
        self.gantt_frame = ttk.Frame(results_frame)
        self.gantt_frame.pack(fill='both', expand=True)

    def setup_memory_tab(self):
        """Setup Memory Management Tab"""
        # Left panel for input
        left_frame = ttk.Frame(self.memory_tab)
        left_frame.pack(side='left', fill='both', padx=10, pady=10)

        ttk.Label(left_frame, text="Memory Management Simulator", font=('Arial', 14, 'bold')).pack(pady=10)

        # Configuration frame
        config_frame = ttk.LabelFrame(left_frame, text="Configuration", padding=10)
        config_frame.pack(fill='x', pady=5)

        ttk.Label(config_frame, text="Number of Frames:").grid(row=0, column=0, sticky='w', pady=2)
        self.frames_entry = ttk.Entry(config_frame, width=15)
        self.frames_entry.grid(row=0, column=1, pady=2)
        self.frames_entry.insert(0, "3")

        ttk.Label(config_frame, text="Page Reference String:").grid(row=1, column=0, sticky='w', pady=2)
        ttk.Label(config_frame, text="(comma-separated)").grid(row=2, column=0, sticky='w', pady=2)
        self.pages_entry = ttk.Entry(config_frame, width=15)
        self.pages_entry.grid(row=1, column=1, rowspan=2, pady=2)
        self.pages_entry.insert(0, "7,0,1,2,0,3,0,4,2,3,0,3,2")

        # Algorithm selection
        algo_frame = ttk.LabelFrame(left_frame, text="Select Algorithm", padding=10)
        algo_frame.pack(fill='x', pady=5)

        self.mem_algo_var = tk.StringVar(value="FIFO")
        ttk.Radiobutton(algo_frame, text="FIFO", variable=self.mem_algo_var, value="FIFO").pack(anchor='w')
        ttk.Radiobutton(algo_frame, text="LRU", variable=self.mem_algo_var, value="LRU").pack(anchor='w')

        # Buttons
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(fill='x', pady=10)

        ttk.Button(button_frame, text="Run Simulation", command=self.run_memory_simulation).pack(fill='x', pady=2)
        ttk.Button(button_frame, text="Clear", command=self.clear_memory).pack(fill='x', pady=2)

        # Right panel for results
        right_frame = ttk.Frame(self.memory_tab)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)

        # Results display
        results_frame = ttk.LabelFrame(right_frame, text="Results", padding=10)
        results_frame.pack(fill='both', expand=True)

        self.memory_results = scrolledtext.ScrolledText(results_frame, height=10, width=60)
        self.memory_results.pack(fill='x', pady=5)

        # Visualization frame
        self.memory_viz_frame = ttk.Frame(results_frame)
        self.memory_viz_frame.pack(fill='both', expand=True)

    def add_process(self):
        """Add a process to the scheduler"""
        try:
            pid = self.pid_entry.get().strip()
            arrival = int(self.arrival_entry.get())
            burst = int(self.burst_entry.get())
            priority = int(self.priority_entry.get())

            if not pid:
                messagebox.showerror("Error", "Process ID cannot be empty")
                return

            if burst <= 0:
                messagebox.showerror("Error", "Burst time must be positive")
                return

            self.cpu_scheduler.add_process(pid, arrival, burst, priority)

            # Update process list
            self.update_process_list()

            # Clear entries
            self.pid_entry.delete(0, tk.END)
            self.arrival_entry.delete(0, tk.END)
            self.burst_entry.delete(0, tk.END)
            self.priority_entry.delete(0, tk.END)
            self.priority_entry.insert(0, "0")

            messagebox.showinfo("Success", f"Process {pid} added successfully")

        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please enter valid numbers.")

    def update_process_list(self):
        """Update the process list display"""
        self.process_list.delete(1.0, tk.END)
        self.process_list.insert(tk.END, f"{'PID':<8} {'Arrival':<8} {'Burst':<8} {'Priority':<8}\n")
        self.process_list.insert(tk.END, "-" * 40 + "\n")

        for p in self.cpu_scheduler.processes:
            self.process_list.insert(tk.END,
                                     f"{p.pid:<8} {p.arrival_time:<8} {p.burst_time:<8} {p.priority:<8}\n")

    def run_cpu_simulation(self):
        """Run CPU scheduling simulation"""
        if not self.cpu_scheduler.processes:
            messagebox.showerror("Error", "Please add at least one process")
            return

        algo = self.algo_var.get()

        try:
            if algo == "FCFS":
                processes, gantt = self.cpu_scheduler.fcfs()
            elif algo == "SJF":
                processes, gantt = self.cpu_scheduler.sjf()
            else:  # Round Robin
                quantum = int(self.quantum_entry.get())
                if quantum <= 0:
                    messagebox.showerror("Error", "Quantum must be positive")
                    return
                processes, gantt = self.cpu_scheduler.round_robin(quantum)

            # Display results
            self.display_cpu_results(processes, gantt, algo)

        except Exception as e:
            messagebox.showerror("Error", f"Simulation failed: {str(e)}")

    def display_cpu_results(self, processes, gantt, algo):
        """Display CPU scheduling results"""
        self.cpu_results.delete(1.0, tk.END)

        # Header
        self.cpu_results.insert(tk.END, f"=== {algo} Scheduling Results ===\n\n")

        # Process details
        self.cpu_results.insert(tk.END,
                                f"{'PID':<8} {'Arrival':<10} {'Burst':<8} {'Completion':<12} {'TAT':<8} {'WT':<8}\n")
        self.cpu_results.insert(tk.END, "-" * 70 + "\n")

        total_tat = 0
        total_wt = 0

        for p in processes:
            self.cpu_results.insert(tk.END,
                                    f"{p.pid:<8} {p.arrival_time:<10} {p.burst_time:<8} {p.completion_time:<12} "
                                    f"{p.turnaround_time:<8} {p.waiting_time:<8}\n")
            total_tat += p.turnaround_time
            total_wt += p.waiting_time

        # Averages
        n = len(processes)
        avg_tat = total_tat / n
        avg_wt = total_wt / n

        self.cpu_results.insert(tk.END, "\n" + "=" * 70 + "\n")
        self.cpu_results.insert(tk.END, f"Average Turnaround Time: {avg_tat:.2f}\n")
        self.cpu_results.insert(tk.END, f"Average Waiting Time: {avg_wt:.2f}\n")

        # Draw Gantt chart
        self.draw_gantt_chart(gantt)

    def draw_gantt_chart(self, gantt):
        """Draw Gantt chart"""
        # Clear previous chart
        for widget in self.gantt_frame.winfo_children():
            widget.destroy()

        if not gantt:
            return

        fig, ax = plt.subplots(figsize=(10, 3))

        colors = plt.cm.Set3(np.linspace(0, 1, 12))
        color_map = {}
        color_idx = 0

        for pid, start, end in gantt:
            if pid not in color_map:
                if pid == 'Idle':
                    color_map[pid] = 'lightgray'
                else:
                    color_map[pid] = colors[color_idx % len(colors)]
                    color_idx += 1

            ax.barh(0, end - start, left=start, height=0.5,
                    color=color_map[pid], edgecolor='black', linewidth=1)

            # Add process label
            mid = (start + end) / 2
            ax.text(mid, 0, str(pid), ha='center', va='center', fontsize=9, fontweight='bold')

        # Set labels
        ax.set_ylim(-0.5, 0.5)
        ax.set_xlim(0, gantt[-1][2])
        ax.set_xlabel('Time', fontsize=10)
        ax.set_yticks([])
        ax.set_title('Gantt Chart', fontsize=12, fontweight='bold')
        ax.grid(True, axis='x', alpha=0.3)

        # Add time markers
        for pid, start, end in gantt:
            ax.axvline(start, color='black', linewidth=0.5, alpha=0.5)
        ax.axvline(gantt[-1][2], color='black', linewidth=0.5, alpha=0.5)

        plt.tight_layout()

        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.gantt_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)

    def clear_cpu(self):
        """Clear CPU scheduler"""
        self.cpu_scheduler.clear_processes()
        self.update_process_list()
        self.cpu_results.delete(1.0, tk.END)

        for widget in self.gantt_frame.winfo_children():
            widget.destroy()

        messagebox.showinfo("Success", "All processes cleared")

    def run_memory_simulation(self):
        """Run memory management simulation"""
        try:
            num_frames = int(self.frames_entry.get())
            if num_frames <= 0:
                messagebox.showerror("Error", "Number of frames must be positive")
                return

            pages_str = self.pages_entry.get().strip()
            pages = [int(p.strip()) for p in pages_str.split(',')]

            if not pages:
                messagebox.showerror("Error", "Page reference string cannot be empty")
                return

            self.memory_manager = MemoryManager(num_frames)
            algo = self.mem_algo_var.get()

            if algo == "FIFO":
                page_faults, history = self.memory_manager.fifo(pages)
            else:  # LRU
                page_faults, history = self.memory_manager.lru(pages)

            # Display results
            self.display_memory_results(pages, history, page_faults, algo, num_frames)

        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please check your values.")
        except Exception as e:
            messagebox.showerror("Error", f"Simulation failed: {str(e)}")

    def display_memory_results(self, pages, history, page_faults, algo, num_frames):
        """Display memory management results"""
        self.memory_results.delete(1.0, tk.END)

        # Header
        self.memory_results.insert(tk.END, f"=== {algo} Page Replacement Results ===\n\n")
        self.memory_results.insert(tk.END, f"Number of Frames: {num_frames}\n")
        self.memory_results.insert(tk.END, f"Page Reference String: {', '.join(map(str, pages))}\n\n")

        # Page table
        self.memory_results.insert(tk.END, f"{'Step':<6} {'Page':<6} {'Frames':<30} {'Fault':<8}\n")
        self.memory_results.insert(tk.END, "-" * 60 + "\n")

        for i, step in enumerate(history):
            frames_str = str(step['frames'])
            fault_str = "Yes" if step['fault'] else "No"
            self.memory_results.insert(tk.END,
                                       f"{i + 1:<6} {step['page']:<6} {frames_str:<30} {fault_str:<8}\n")

        # Summary
        hit_rate = ((len(pages) - page_faults) / len(pages)) * 100
        self.memory_results.insert(tk.END, "\n" + "=" * 60 + "\n")
        self.memory_results.insert(tk.END, f"Total Page Faults: {page_faults}\n")
        self.memory_results.insert(tk.END, f"Total Page References: {len(pages)}\n")
        self.memory_results.insert(tk.END, f"Page Fault Rate: {(page_faults / len(pages) * 100):.2f}%\n")
        self.memory_results.insert(tk.END, f"Page Hit Rate: {hit_rate:.2f}%\n")

        # Visualize
        self.visualize_memory(history, num_frames, algo)

    def visualize_memory(self, history, num_frames, algo):
        """Visualize memory state changes"""
        # Clear previous visualization
        for widget in self.memory_viz_frame.winfo_children():
            widget.destroy()

        if not history:
            return

        fig, ax = plt.subplots(figsize=(12, 4))

        # Create a matrix for visualization
        steps = len(history)
        matrix = np.full((num_frames, steps), -1, dtype=int)

        for i, step in enumerate(history):
            for j, page in enumerate(step['frames']):
                matrix[j][i] = page

        # Create color map
        unique_pages = set()
        for step in history:
            unique_pages.update(step['frames'])

        colors_list = plt.cm.Set3(np.linspace(0, 1, max(12, len(unique_pages))))
        page_colors = {page: colors_list[i % len(colors_list)] for i, page in enumerate(sorted(unique_pages))}
        page_colors[-1] = 'white'  # Empty slots

        # Draw grid
        for i in range(num_frames):
            for j in range(steps):
                page = matrix[i][j]
                color = page_colors.get(page, 'white')

                rect = mpatches.Rectangle((j, num_frames - i - 1), 1, 1,
                                          linewidth=1, edgecolor='black',
                                          facecolor=color)
                ax.add_patch(rect)

                if page != -1:
                    ax.text(j + 0.5, num_frames - i - 0.5, str(page),
                            ha='center', va='center', fontsize=9, fontweight='bold')

        # Mark page faults
        for i, step in enumerate(history):
            if step['fault']:
                ax.text(i + 0.5, -0.3, 'F', ha='center', va='center',
                        color='red', fontsize=10, fontweight='bold')

        ax.set_xlim(0, steps)
        ax.set_ylim(-0.5, num_frames)
        ax.set_xlabel('Reference Step', fontsize=10)
        ax.set_ylabel('Frame Number', fontsize=10)
        ax.set_title(f'{algo} Memory State Visualization (F = Page Fault)',
                     fontsize=12, fontweight='bold')
        ax.set_xticks(np.arange(0.5, steps, 1))
        ax.set_xticklabels(range(1, steps + 1))
        ax.set_yticks(np.arange(0.5, num_frames, 1))
        ax.set_yticklabels(range(num_frames, 0, -1))
        ax.grid(False)

        plt.tight_layout()

        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.memory_viz_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
#to clear the ref string in memory management section
    def clear_memory(self):
        """Clear memory management results"""
        self.memory_results.delete(1.0, tk.END)

        for widget in self.memory_viz_frame.winfo_children():
            widget.destroy()
        messagebox.showinfo("Success", "Memory simulation cleared")

def main():
    root = tk.Tk()
    app = OSSimulatorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()