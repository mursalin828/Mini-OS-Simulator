
import tkinter as tk
from tkinter import ttk, messagebox

from modules.cpu_scheduling import (
    fcfs_scheduling,
    sjf_scheduling
)


class CPUSchedulingPage:

    def __init__(self, parent):

        self.parent = parent
        self.processes = []

        # Application colors
        self.bg_color = "#F4F7FB"
        self.sidebar_color = "#172B4D"
        self.primary_color = "#2563EB"
        self.text_color = "#1E293B"
        self.secondary_color = "#64748B"
        self.border_color = "#E2E8F0"

        self.algorithm_var = tk.StringVar(value="FCFS")

        self.configure_styles()
        self.create_page()

        self.algorithm_var.trace_add(
            "write",
            lambda *_: self.update_stats()
        )

    # ==========================================
    # STYLING
    # ==========================================

    def configure_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TEntry",
            padding=9,
            font=("Arial", 10),
            fieldbackground="white"
        )

        style.configure(
            "TCombobox",
            padding=8,
            font=("Arial", 10)
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", "white")],
            foreground=[("readonly", self.text_color)]
        )

        style.configure(
            "Treeview",
            background="white",
            foreground=self.text_color,
            fieldbackground="white",
            rowheight=38,
            font=("Arial", 10),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#EAF0F8",
            foreground=self.sidebar_color,
            font=("Arial", 10, "bold"),
            padding=11,
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", self.sidebar_color)]
        )

    # ==========================================
    # SCROLLABLE MAIN PAGE
    # ==========================================

    def create_page(self):

        self.container = tk.Frame(
            self.parent,
            bg=self.bg_color
        )

        self.container.pack(
            fill="both",
            expand=True
        )

        self.canvas = tk.Canvas(
            self.container,
            bg=self.bg_color,
            highlightthickness=0
        )

        self.scrollbar = ttk.Scrollbar(
            self.container,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.page = tk.Frame(
            self.canvas,
            bg=self.bg_color
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.page,
            anchor="nw"
        )

        self.page.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.update_canvas_width
        )

        # Mouse wheel scrolling (Linux)
        self.canvas.bind_all(
            "<Button-4>",
            self.scroll_up
        )

        self.canvas.bind_all(
            "<Button-5>",
            self.scroll_down
        )

        # Header
        self.create_header()

        # Important: Statistics come first
        self.create_stats_section()

        # Main sections
        self.create_input_section()
        self.create_process_section()
        self.create_result_section()
        self.create_gantt_section()

        self.update_stats()

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def update_canvas_width(self, event):

        self.canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    def scroll_up(self, event):

        self.canvas.yview_scroll(-1, "units")

    def scroll_down(self, event):

        self.canvas.yview_scroll(1, "units")

    # ==========================================
    # HEADER
    # ==========================================

    def create_header(self):

        header = tk.Frame(
            self.page,
            bg=self.bg_color
        )

        header.pack(
            fill="x",
            pady=(0, 18)
        )

        tk.Label(
            header,
            text="CPU Scheduling",
            font=("Arial", 25, "bold"),
            fg=self.text_color,
            bg=self.bg_color
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Manage processes and analyze CPU scheduling performance.",
            font=("Arial", 10),
            fg=self.secondary_color,
            bg=self.bg_color
        ).pack(anchor="w", pady=(5, 0))

    # ==========================================
    # REUSABLE CARD
    # ==========================================

    def create_card(self, parent, padding=18):

        return tk.Frame(
            parent,
            bg="white",
            padx=padding,
            pady=padding,
            highlightbackground=self.border_color,
            highlightthickness=1
        )

    # ==========================================
    # STATISTICS CARDS
    # ==========================================

    def create_stats_section(self):

        stats_frame = tk.Frame(
            self.page,
            bg=self.bg_color
        )

        stats_frame.pack(
            fill="x",
            pady=(0, 16)
        )

        self.stat_values = {}

        cards = [
            ("Total Processes", "0", "#2563EB"),
            ("Avg. Waiting Time", "--", "#16A34A"),
            ("Avg. Turnaround Time", "--", "#9333EA"),
            ("Algorithm", "FCFS", "#D97706")
        ]

        for index, (title, value, color) in enumerate(cards):

            card = tk.Frame(
                stats_frame,
                bg="white",
                padx=14,
                pady=15,
                highlightbackground=self.border_color,
                highlightthickness=1
            )

            card.grid(
                row=0,
                column=index,
                sticky="nsew",
                padx=(0 if index == 0 else 5, 0 if index == 3 else 5)
            )

            stats_frame.grid_columnconfigure(
                index,
                weight=1
            )

            tk.Label(
                card,
                text=title.upper(),
                font=("Arial", 8, "bold"),
                fg=self.secondary_color,
                bg="white"
            ).pack(anchor="w")

            value_label = tk.Label(
                card,
                text=value,
                font=("Arial", 21, "bold"),
                fg=color,
                bg="white"
            )

            value_label.pack(
                anchor="w",
                pady=(8, 0)
            )

            self.stat_values[title] = value_label

    def update_stats(self, output=None):

        if not hasattr(self, "stat_values"):
            return

        self.stat_values["Total Processes"].config(
            text=str(len(self.processes))
        )

        self.stat_values["Algorithm"].config(
            text=self.algorithm_var.get()
        )

        if output:

            self.stat_values["Avg. Waiting Time"].config(
                text=f'{output["average_waiting_time"]:.2f}'
            )

            self.stat_values["Avg. Turnaround Time"].config(
                text=f'{output["average_turnaround_time"]:.2f}'
            )

        else:

            self.stat_values["Avg. Waiting Time"].config(
                text="--"
            )

            self.stat_values["Avg. Turnaround Time"].config(
                text="--"
            )

    # ==========================================
    # REUSABLE BUTTON
    # ==========================================

    def create_button(self, parent, text, command, bg, fg):

        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 10, "bold"),
            bg=bg,
            fg=fg,
            activebackground=bg,
            activeforeground=fg,
            relief="flat",
            bd=0,
            padx=17,
            pady=10,
            cursor="hand2",
            highlightthickness=0
        )

    # ==========================================
    # INPUT FIELD
    # ==========================================

    def create_input(self, parent, label, column):

        frame = tk.Frame(
            parent,
            bg="white"
        )

        frame.grid(
            row=0,
            column=column,
            padx=7,
            sticky="ew"
        )

        tk.Label(
            frame,
            text=label,
            bg="white",
            fg=self.secondary_color,
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        entry = ttk.Entry(
            frame,
            width=16
        )

        entry.pack(
            fill="x",
            pady=(7, 0),
            ipady=3
        )

        if label == "Process ID":
            entry.insert(0, "P1")

        return entry

    # ==========================================
    # PROCESS CONFIGURATION
    # ==========================================

    def create_input_section(self):

        card = self.create_card(self.page, 20)

        card.pack(
            fill="x",
            pady=(0, 16)
        )

        tk.Label(
            card,
            text="Process Configuration",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 16))

        input_frame = tk.Frame(
            card,
            bg="white"
        )

        input_frame.pack(fill="x")

        input_frame.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        # Algorithm
        algorithm_frame = tk.Frame(
            input_frame,
            bg="white"
        )

        algorithm_frame.grid(
            row=0,
            column=0,
            padx=7,
            sticky="ew"
        )

        tk.Label(
            algorithm_frame,
            text="Algorithm",
            bg="white",
            fg=self.secondary_color,
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        self.algorithm_menu = ttk.Combobox(
            algorithm_frame,
            textvariable=self.algorithm_var,
            values=["FCFS", "SJF"],
            state="readonly",
            width=15
        )

        self.algorithm_menu.pack(
            fill="x",
            pady=(7, 0),
            ipady=3
        )

        # Other inputs
        self.pid_entry = self.create_input(
            input_frame, "Process ID", 1
        )

        self.arrival_entry = self.create_input(
            input_frame, "Arrival Time", 2
        )

        self.burst_entry = self.create_input(
            input_frame, "Burst Time", 3
        )

        # Buttons
        button_frame = tk.Frame(
            card,
            bg="white"
        )

        button_frame.pack(
            anchor="w",
            pady=(18, 0)
        )

        self.create_button(
            button_frame,
            "+ Add Process",
            self.add_process,
            self.primary_color,
            "white"
        ).pack(side="left", padx=(0, 8))

        self.create_button(
            button_frame,
            "Run Simulation",
            self.run_simulation,
            "#16A34A",
            "white"
        ).pack(side="left", padx=8)

        self.create_button(
            button_frame,
            "Clear All",
            self.clear_all,
            "#E2E8F0",
            self.text_color
        ).pack(side="left", padx=8)



    # ==========================================
    # PROCESS LIST TABLE
    # ==========================================

    def create_process_section(self):

        card = self.create_card(self.page, 20)

        card.pack(
            fill="x",
            pady=(0, 16)
        )

        tk.Label(
            card,
            text="Process List",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 14))

        columns = (
            "pid",
            "arrival",
            "burst"
        )

        self.process_table = ttk.Treeview(
            card,
            columns=columns,
            show="headings",
            height=4
        )

        headings = {
            "pid": "Process ID",
            "arrival": "Arrival Time",
            "burst": "Burst Time"
        }

        for column in columns:

            self.process_table.heading(
                column,
                text=headings[column]
            )

            self.process_table.column(
                column,
                anchor="center",
                width=150
            )

        self.process_table.tag_configure(
            "even",
            background="#F8FAFC"
        )

        self.process_table.tag_configure(
            "odd",
            background="white"
        )

        self.process_table.pack(
            fill="x"
        )

    # ==========================================
    # SIMULATION RESULT TABLE
    # ==========================================

    def create_result_section(self):

        card = self.create_card(self.page, 20)

        card.pack(
            fill="x",
            pady=(0, 16)
        )

        tk.Label(
            card,
            text="Simulation Results",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 14))

        columns = (
            "pid",
            "start",
            "completion",
            "turnaround",
            "waiting"
        )

        self.result_table = ttk.Treeview(
            card,
            columns=columns,
            show="headings",
            height=4
        )

        headings = {
            "pid": "Process",
            "start": "Start Time",
            "completion": "Completion Time",
            "turnaround": "Turnaround Time",
            "waiting": "Waiting Time"
        }

        for column in columns:

            self.result_table.heading(
                column,
                text=headings[column]
            )

            self.result_table.column(
                column,
                anchor="center",
                width=135
            )

        self.result_table.tag_configure(
            "even",
            background="#F8FAFC"
        )

        self.result_table.tag_configure(
            "odd",
            background="white"
        )

        self.result_table.pack(
            fill="x"
        )

        # Average time information
        average_frame = tk.Frame(
            card,
            bg="white"
        )

        average_frame.pack(
            fill="x",
            pady=(17, 0)
        )

        self.waiting_label = tk.Label(
            average_frame,
            text="Average Waiting Time: --",
            font=("Arial", 10, "bold"),
            fg=self.primary_color,
            bg="white"
        )

        self.waiting_label.pack(
            side="left",
            padx=(0, 25)
        )

        self.turnaround_label = tk.Label(
            average_frame,
            text="Average Turnaround Time: --",
            font=("Arial", 10, "bold"),
            fg="#16A34A",
            bg="white"
        )

        self.turnaround_label.pack(
            side="left"
        )

    # ==========================================
    # GANTT CHART
    # ==========================================

    def create_gantt_section(self):

        card = self.create_card(self.page, 20)

        card.pack(
            fill="x",
            pady=(0, 10)
        )

        tk.Label(
            card,
            text="CPU Execution Timeline",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        tk.Label(
            card,
            text="Visual representation of process execution order.",
            font=("Arial", 9),
            bg="white",
            fg=self.secondary_color
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        self.gantt_canvas = tk.Canvas(
            card,
            height=105,
            bg="white",
            highlightthickness=0
        )

        self.gantt_canvas.pack(
            fill="x"
        )

        self.gantt_scrollbar = ttk.Scrollbar(
            card,
            orient="horizontal",
            command=self.gantt_canvas.xview
        )

        self.gantt_canvas.configure(
            xscrollcommand=self.gantt_scrollbar.set
        )

        self.gantt_scrollbar.pack(
            fill="x",
            pady=(8, 0)
        )

        # Initial message
        self.gantt_canvas.create_text(
            20,
            40,
            text="Run simulation to generate Gantt Chart",
            anchor="w",
            fill=self.secondary_color,
            font=("Arial", 10)
        )

    def draw_gantt_chart(self, chart):

        self.gantt_canvas.delete("all")

        if not chart:
            return

        scale = 55

        x = 20
        y1 = 15
        y2 = 58

        colors = [
            "#2563EB",
            "#16A34A",
            "#9333EA",
            "#D97706",
            "#0891B2",
            "#DB2777",
            "#4F46E5",
            "#0F766E"
        ]

        process_colors = {}
        color_index = 0

        for item in chart:

            duration = item["end"] - item["start"]

            width = max(duration * scale, 35)

            pid = item["process"]

            if pid == "Idle":

                color = "#94A3B8"

            else:

                if pid not in process_colors:

                    process_colors[pid] = colors[
                        color_index % len(colors)
                    ]

                    color_index += 1

                color = process_colors[pid]

            # Process block
            self.gantt_canvas.create_rectangle(
                x,
                y1,
                x + width,
                y2,
                fill=color,
                outline="white",
                width=2
            )

            # Process name
            self.gantt_canvas.create_text(
                x + width / 2,
                (y1 + y2) / 2,
                text=pid,
                fill="white",
                font=("Arial", 10, "bold")
            )

            # Start time
            self.gantt_canvas.create_text(
                x,
                y2 + 17,
                text=str(item["start"]),
                anchor="n",
                fill=self.text_color,
                font=("Arial", 9, "bold")
            )

            x += width

        # Final completion time
        self.gantt_canvas.create_text(
            x,
            y2 + 17,
            text=str(chart[-1]["end"]),
            anchor="n",
            fill=self.text_color,
            font=("Arial", 9, "bold")
        )

        self.gantt_canvas.configure(
            scrollregion=(0, 0, x + 35, 100)
        )

        self.gantt_canvas.xview_moveto(0)

    # ==========================================
    # CLEAR PREVIOUS RESULTS
    # ==========================================

    def clear_results(self):

        for item in self.result_table.get_children():

            self.result_table.delete(item)

        self.gantt_canvas.delete("all")

        self.gantt_canvas.create_text(
            20,
            40,
            text="Run simulation to generate Gantt Chart",
            anchor="w",
            fill=self.secondary_color,
            font=("Arial", 10)
        )

        self.waiting_label.config(
            text="Average Waiting Time: --"
        )

        self.turnaround_label.config(
            text="Average Turnaround Time: --"
        )

        self.update_stats()

    # ==========================================
    # ADD PROCESS
    # ==========================================

    def add_process(self):

        pid = self.pid_entry.get().strip()

        arrival = self.arrival_entry.get().strip()

        burst = self.burst_entry.get().strip()

        # Check empty input
        if not pid or not arrival or not burst:

            messagebox.showwarning(
                "Missing Input",
                "Please fill in all fields."
            )

            return

        # Validate numerical values
        try:

            arrival = int(arrival)

            burst = int(burst)

            if arrival < 0 or burst <= 0:

                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Arrival Time must be >= 0 "
                "and Burst Time must be > 0."
            )

            return

        # Check duplicate process ID
        if any(
            p["pid"].lower() == pid.lower()
            for p in self.processes
        ):

            messagebox.showerror(
                "Duplicate Process",
                "Process ID already exists."
            )

            return

        # Create process
        process = {
            "pid": pid,
            "arrival": arrival,
            "burst": burst
        }

        self.processes.append(process)

        # Add to table
        index = len(self.processes) - 1

        tag = "even" if index % 2 == 0 else "odd"

        self.process_table.insert(
            "",
            "end",
            values=(
                pid,
                arrival,
                burst
            ),
            tags=(tag,)
        )

        # Clear old results
        self.clear_results()

        # Update next process ID
        self.pid_entry.delete(0, tk.END)

        self.pid_entry.insert(
            0,
            f"P{len(self.processes) + 1}"
        )

        self.arrival_entry.delete(0, tk.END)

        self.burst_entry.delete(0, tk.END)

        self.arrival_entry.focus()

    # ==========================================
    # RUN SIMULATION
    # ==========================================

    def run_simulation(self):

        if not self.processes:

            messagebox.showwarning(
                "No Processes",
                "Please add at least one process."
            )

            return

        try:

            if self.algorithm_var.get() == "FCFS":

                output = fcfs_scheduling(
                    self.processes
                )

            else:

                output = sjf_scheduling(
                    self.processes
                )

            self.show_results(output)

            self.update_stats(output)

        except (KeyError, TypeError, ValueError) as error:

            messagebox.showerror(
                "Simulation Error",
                f"Could not process simulation:\n{error}"
            )

    # ==========================================
    # DISPLAY RESULTS
    # ==========================================

    def show_results(self, output):

        for item in self.result_table.get_children():

            self.result_table.delete(item)

        for index, process in enumerate(output["results"]):

            tag = "even" if index % 2 == 0 else "odd"

            self.result_table.insert(
                "",
                "end",
                values=(
                    process["pid"],
                    process["start"],
                    process["completion"],
                    process["turnaround"],
                    process["waiting"]
                ),
                tags=(tag,)
            )

        # Average waiting time
        self.waiting_label.config(
            text=(
                "Average Waiting Time: "
                f'{output["average_waiting_time"]:.2f}'
            )
        )

        # Average turnaround time
        self.turnaround_label.config(
            text=(
                "Average Turnaround Time: "
                f'{output["average_turnaround_time"]:.2f}'
            )
        )

        # Draw Gantt chart
        self.draw_gantt_chart(
            output["gantt_chart"]
        )

    # ==========================================
    # CLEAR ALL
    # ==========================================

    def clear_all(self):

        self.processes.clear()

        # Clear process table
        for item in self.process_table.get_children():

            self.process_table.delete(item)

        # Clear result table and chart
        self.clear_results()

        # Reset inputs
        self.pid_entry.delete(0, tk.END)

        self.pid_entry.insert(
            0,
            "P1"
        )

        self.arrival_entry.delete(0, tk.END)

        self.burst_entry.delete(0, tk.END)

        # Reset algorithm
        self.algorithm_var.set("FCFS")

        # Reset statistics
        self.update_stats()
