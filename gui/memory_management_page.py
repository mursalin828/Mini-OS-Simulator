
import tkinter as tk
from tkinter import ttk, messagebox

from modules.memory_management import first_fit, best_fit


class MemoryManagementPage(tk.Frame):

    def __init__(self, parent):

        super().__init__(parent, bg="#F4F7FB")

        self.parent = parent
        self.processes = []
        self.result = None

        self.bg_color = "#F4F7FB"
        self.primary = "#2563EB"
        self.text_color = "#1E293B"
        self.secondary = "#64748B"

        self.create_styles()
        self.create_header()
        self.create_configuration()
        self.create_process_table()
        self.create_statistics()
        self.create_memory_visualization()
        self.create_result_table()

    # ======================================
    # STYLES
    # ======================================

    def create_styles(self):

        style = ttk.Style()

        style.configure(
            "Memory.Treeview",
            font=("Arial", 10),
            rowheight=35,
            background="white",
            fieldbackground="white"
        )

        style.configure(
            "Memory.Treeview.Heading",
            font=("Arial", 10, "bold"),
            background="#E8EEF8",
            foreground=self.text_color,
            padding=10
        )

    def create_card(self, parent, padding=20):

        return tk.Frame(
            parent,
            bg="white",
            padx=padding,
            pady=padding,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

    def create_button(self, parent, text, command, color=None):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color or self.primary,
            fg="white",
            activebackground=color or self.primary,
            activeforeground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=16,
            pady=10,
            cursor="hand2"
        )

    # ======================================
    # HEADER
    # ======================================

    def create_header(self):

        header = tk.Frame(
            self,
            bg=self.bg_color
        )

        header.pack(fill="x", pady=(0, 20))

        tk.Label(
            header,
            text="Memory Management",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Manage memory blocks and simulate allocation algorithms.",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.secondary
        ).pack(anchor="w", pady=(5, 0))

    # ======================================
    # CONFIGURATION
    # ======================================

    def create_configuration(self):

        card = self.create_card(self)
        card.pack(fill="x", pady=(0, 15))

        tk.Label(
            card,
            text="Memory Configuration",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 15))

        input_frame = tk.Frame(card, bg="white")
        input_frame.pack(fill="x")

        # Memory blocks
        block_frame = tk.Frame(input_frame, bg="white")
        block_frame.pack(side="left", fill="x", expand=True, padx=(0, 15))

        tk.Label(
            block_frame,
            text="Memory Blocks (KB)",
            bg="white",
            fg=self.secondary,
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        self.block_entry = tk.Entry(
            block_frame,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )

        self.block_entry.pack(fill="x", pady=(7, 0), ipady=8)

        self.block_entry.insert(
            0,
            "100, 500, 200, 300, 600"
        )

        # Algorithm
        algorithm_frame = tk.Frame(input_frame, bg="white")
        algorithm_frame.pack(side="left", padx=(0, 15))

        tk.Label(
            algorithm_frame,
            text="Allocation Algorithm",
            bg="white",
            fg=self.secondary,
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        self.algorithm_var = tk.StringVar(value="First Fit")

        self.algorithm_select = ttk.Combobox(
            algorithm_frame,
            textvariable=self.algorithm_var,
            values=["First Fit", "Best Fit"],
            state="readonly",
            width=17,
            font=("Arial", 10)
        )

        self.algorithm_select.pack(
            pady=(7, 0),
            ipady=5
        )

        # Buttons
        button_frame = tk.Frame(card, bg="white")
        button_frame.pack(fill="x", pady=(17, 0))

        self.create_button(
            button_frame,
            "Run Simulation",
            self.run_simulation,
            "#16A34A"
        ).pack(side="left", padx=(0, 10))

        self.create_button(
            button_frame,
            "Clear All",
            self.clear_all,
            "#64748B"
        ).pack(side="left")

        # Process input
        process_card = self.create_card(self)
        process_card.pack(fill="x", pady=(0, 15))

        tk.Label(
            process_card,
            text="Process Configuration",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 12))

        process_input = tk.Frame(process_card, bg="white")
        process_input.pack(fill="x")

        tk.Label(
            process_input,
            text="Process ID",
            bg="white",
            fg=self.secondary
        ).pack(side="left")

        self.pid_entry = tk.Entry(
            process_input,
            width=12,
            font=("Arial", 10)
        )

        self.pid_entry.pack(
            side="left",
            padx=(8, 20),
            ipady=6
        )

        self.pid_entry.insert(0, "P1")

        tk.Label(
            process_input,
            text="Process Size (KB)",
            bg="white",
            fg=self.secondary
        ).pack(side="left")

        self.size_entry = tk.Entry(
            process_input,
            width=15,
            font=("Arial", 10)
        )

        self.size_entry.pack(
            side="left",
            padx=8,
            ipady=6
        )

        self.create_button(
            process_input,
            "+ Add Process",
            self.add_process
        ).pack(side="left", padx=8)

    # ======================================
    # PROCESS TABLE
    # ======================================

    def create_process_table(self):

        card = self.create_card(self)
        card.pack(fill="x", pady=(0, 15))

        tk.Label(
            card,
            text="Process List",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 12))

        columns = ("pid", "size")

        self.process_table = ttk.Treeview(
            card,
            columns=columns,
            show="headings",
            height=3,
            style="Memory.Treeview"
        )

        self.process_table.heading("pid", text="Process ID")
        self.process_table.heading("size", text="Required Memory (KB)")

        self.process_table.column("pid", anchor="center", width=180)
        self.process_table.column("size", anchor="center", width=220)

        self.process_table.pack(fill="x")

    # ======================================
    # STATISTICS
    # ======================================

    def create_statistics(self):

        tk.Label(
            self,
            text="Memory Statistics",
            font=("Arial", 14, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 10))

        stats_frame = tk.Frame(self, bg=self.bg_color)
        stats_frame.pack(fill="x", pady=(0, 15))

        self.stat_labels = {}

        stats = [
            ("Total Memory", "total", "#2563EB"),
            ("Allocated Memory", "allocated", "#16A34A"),
            ("Free Memory", "free", "#D97706"),
            ("Internal Fragmentation", "fragmentation", "#9333EA")
        ]

        for title, key, color in stats:

            card = self.create_card(stats_frame, 15)

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(0, 10)
            )

            tk.Label(
                card,
                text=title,
                bg="white",
                fg=self.secondary,
                font=("Arial", 9)
            ).pack(anchor="w")

            value = tk.Label(
                card,
                text="--",
                bg="white",
                fg=color,
                font=("Arial", 18, "bold")
            )

            value.pack(anchor="w", pady=(8, 0))

            self.stat_labels[key] = value

    # ======================================
    # MEMORY VISUALIZATION
    # ======================================

    def create_memory_visualization(self):

        card = self.create_card(self)
        card.pack(fill="x", pady=(0, 15))

        tk.Label(
            card,
            text="Memory Block Visualization",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w")

        self.memory_canvas = tk.Canvas(
            card,
            height=190,
            bg="white",
            highlightthickness=0
        )

        self.memory_canvas.pack(fill="x", pady=(12, 0))

        self.memory_canvas.create_text(
            20,
            40,
            text="Run simulation to visualize memory allocation.",
            anchor="w",
            fill=self.secondary
        )

        legend = tk.Frame(card, bg="white")
        legend.pack(anchor="w", pady=(10, 0))

        for color, text in [
            ("#16A34A", "Allocated"),
            ("#E2E8F0", "Free")
        ]:

            tk.Label(
                legend,
                text="■",
                fg=color,
                bg="white",
                font=("Arial", 12)
            ).pack(side="left")

            tk.Label(
                legend,
                text=text,
                fg=self.secondary,
                bg="white",
                font=("Arial", 9)
            ).pack(side="left", padx=(3, 15))

    # ======================================
    # RESULT TABLE
    # ======================================

    def create_result_table(self):

        card = self.create_card(self)
        card.pack(fill="x", pady=(0, 15))

        tk.Label(
            card,
            text="Allocation Results",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 12))

        columns = (
            "pid",
            "size",
            "block",
            "block_size",
            "fragmentation",
            "status"
        )

        self.result_table = ttk.Treeview(
            card,
            columns=columns,
            show="headings",
            height=5,
            style="Memory.Treeview"
        )

        headings = {
            "pid": "Process",
            "size": "Process Size",
            "block": "Memory Block",
            "block_size": "Block Size",
            "fragmentation": "Fragmentation",
            "status": "Status"
        }

        for col in columns:

            self.result_table.heading(
                col,
                text=headings[col]
            )

            self.result_table.column(
                col,
                anchor="center",
                width=120
            )

        self.result_table.tag_configure(
            "success",
            foreground="#15803D"
        )

        self.result_table.tag_configure(
            "failed",
            foreground="#DC2626"
        )

        self.result_table.pack(fill="x")

    # ======================================
    # ADD PROCESS
    # ======================================

    def add_process(self):

        pid = self.pid_entry.get().strip()
        size = self.size_entry.get().strip()

        if not pid or not size:

            messagebox.showwarning(
                "Missing Input",
                "Please enter Process ID and Size."
            )
            return

        try:
            size = int(size)

            if size <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Process size must be a positive integer."
            )
            return

        if any(p["pid"].lower() == pid.lower() for p in self.processes):

            messagebox.showerror(
                "Duplicate Process",
                "Process ID already exists."
            )
            return

        self.processes.append({
            "pid": pid,
            "size": size
        })

        self.process_table.insert(
            "",
            "end",
            values=(pid, size)
        )

        self.pid_entry.delete(0, tk.END)
        self.pid_entry.insert(0, f"P{len(self.processes) + 1}")

        self.size_entry.delete(0, tk.END)

        self.clear_results()

        self.size_entry.focus()

    # ======================================
    # RUN SIMULATION
    # ======================================

    def run_simulation(self):

        if not self.processes:

            messagebox.showwarning(
                "No Processes",
                "Please add at least one process."
            )
            return

        try:

            raw_blocks = self.block_entry.get().strip()

            blocks = [
                int(value.strip())
                for value in raw_blocks.split(",")
            ]

            if not blocks or any(size <= 0 for size in blocks):
                raise ValueError

            if self.algorithm_var.get() == "First Fit":

                self.result = first_fit(
                    blocks,
                    self.processes
                )

            else:

                self.result = best_fit(
                    blocks,
                    self.processes
                )

            self.display_results()

        except (ValueError, TypeError) as error:

            messagebox.showerror(
                "Simulation Error",
                str(error)
            )

    # ======================================
    # DISPLAY RESULTS
    # ======================================

    def display_results(self):

        result = self.result

        self.update_statistics(result)
        self.update_result_table(result)
        self.draw_memory(result)

    def update_statistics(self, result):

        values = {
            "total": result["total_memory"],
            "allocated": result["allocated_memory"],
            "free": result["free_memory"],
            "fragmentation": result["internal_fragmentation"]
        }

        for key, value in values.items():

            self.stat_labels[key].config(
                text=f"{value:,} KB"
            )

    def update_result_table(self, result):

        for item in self.result_table.get_children():

            self.result_table.delete(item)

        for item in result["allocations"]:

            tag = (
                "success"
                if item["status"] == "Allocated"
                else "failed"
            )

            self.result_table.insert(
                "",
                "end",
                values=(
                    item["pid"],
                    f'{item["process_size"]} KB',
                    item["block_id"],
                    (
                        f'{item["block_size"]} KB'
                        if item["block_size"] else "--"
                    ),
                    f'{item["fragmentation"]} KB',
                    item["status"]
                ),
                tags=(tag,)
            )

    # ======================================
    # DRAW MEMORY BLOCKS
    # ======================================

    def draw_memory(self, result):

        canvas = self.memory_canvas
        canvas.delete("all")

        blocks = result["blocks"]

        allocated = {
            item["block_id"]: item
            for item in result["allocations"]
            if item["status"] == "Allocated"
        }

        x = 15
        y = 35

        canvas_width = max(canvas.winfo_width(), 650)

        gap = 10

        block_width = min(
            110,
            max(65, (canvas_width - 40) / len(blocks) - gap)
        )

        for block in blocks:

            block_id = block["block_id"]

            is_allocated = block_id in allocated

            color = "#16A34A" if is_allocated else "#E2E8F0"

            foreground = "white" if is_allocated else self.text_color

            canvas.create_rectangle(
                x,
                y,
                x + block_width,
                y + 65,
                fill=color,
                outline=color
            )

            canvas.create_text(
                x + block_width / 2,
                y + 19,
                text=block_id,
                fill=foreground,
                font=("Arial", 10, "bold")
            )

            canvas.create_text(
                x + block_width / 2,
                y + 43,
                text=f'{block["size"]} KB',
                fill=foreground,
                font=("Arial", 9)
            )

            process = allocated.get(block_id)

            if process:

                canvas.create_text(
                    x + block_width / 2,
                    y + 83,
                    text=process["pid"],
                    fill="#16A34A",
                    font=("Arial", 9, "bold")
                )

            else:

                canvas.create_text(
                    x + block_width / 2,
                    y + 83,
                    text="FREE",
                    fill=self.secondary,
                    font=("Arial", 9)
                )

            x += block_width + gap

        canvas.configure(
            scrollregion=(0, 0, x + 20, 150)
        )

    # ======================================
    # CLEAR RESULTS
    # ======================================

    def clear_results(self):

        self.result = None

        for item in self.result_table.get_children():

            self.result_table.delete(item)

        for label in self.stat_labels.values():

            label.config(text="--")

        self.memory_canvas.delete("all")

        self.memory_canvas.create_text(
            20,
            40,
            text="Run simulation to visualize memory allocation.",
            anchor="w",
            fill=self.secondary
        )

    # ======================================
    # CLEAR ALL
    # ======================================

    def clear_all(self):

        self.processes.clear()

        for item in self.process_table.get_children():

            self.process_table.delete(item)

        self.pid_entry.delete(0, tk.END)
        self.pid_entry.insert(0, "P1")

        self.size_entry.delete(0, tk.END)

        self.block_entry.delete(0, tk.END)
        self.block_entry.insert(
            0,
            "100, 500, 200, 300, 600"
        )

        self.algorithm_var.set("First Fit")

        self.clear_results()
