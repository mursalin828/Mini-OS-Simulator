
import tkinter as tk
from tkinter import ttk, messagebox

from modules.page_replacement import simulate_page_replacement


class PageReplacementPage:

    def __init__(self, parent):

        self.parent = parent

        self.bg_color = "#F4F7FB"
        self.sidebar_color = "#172B4D"
        self.primary_color = "#2563EB"
        self.text_color = "#1E293B"
        self.secondary_color = "#64748B"
        self.border_color = "#E2E8F0"

        self.algorithm_var = tk.StringVar(value="FIFO")
        self.reference_var = tk.StringVar()
        self.frame_var = tk.StringVar(value="3")

        self.configure_styles()
        self.create_page()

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
            font=("Arial", 9, "bold"),
            padding=10,
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", self.sidebar_color)]
        )

    # ==========================================
    # PAGE LAYOUT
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

        self.canvas.bind_all(
            "<Button-4>",
            self.scroll_up
        )

        self.canvas.bind_all(
            "<Button-5>",
            self.scroll_down
        )

        # Create sections
        self.create_header()
        self.create_stats_section()
        self.create_input_section()
        self.create_result_section()
        self.create_summary_section()

        self.update_stats()

    # ==========================================
    # SCROLLING
    # ==========================================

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
            text="Page Replacement",
            font=("Arial", 25, "bold"),
            fg=self.text_color,
            bg=self.bg_color
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Simulate page replacement algorithms and analyze memory performance.",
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
    # STATISTICS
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
            ("Total Pages", "0", "#2563EB"),
            ("Page Faults", "--", "#DC2626"),
            ("Page Hits", "--", "#16A34A"),
            ("Hit Ratio", "--", "#9333EA")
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
                padx=5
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

        self.stat_values["Total Pages"].config(
            text=str(len(self.reference_pages))
            if hasattr(self, "reference_pages") else "0"
        )

        if output:

            self.stat_values["Page Faults"].config(
                text=str(output["page_faults"])
            )

            self.stat_values["Page Hits"].config(
                text=str(output["page_hits"])
            )

            self.stat_values["Hit Ratio"].config(
                text=f'{output["hit_ratio"]:.2f}%'
            )

        else:

            for name in [
                "Page Faults",
                "Page Hits",
                "Hit Ratio"
            ]:

                self.stat_values[name].config(text="--")

    # ==========================================
    # BUTTON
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
    # INPUT SECTION
    # ==========================================

    def create_input_section(self):

        card = self.create_card(self.page, 20)

        card.pack(
            fill="x",
            pady=(0, 16)
        )

        tk.Label(
            card,
            text="Simulation Configuration",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 16))

        input_frame = tk.Frame(
            card,
            bg="white"
        )

        input_frame.pack(fill="x")

        for i in range(3):

            input_frame.grid_columnconfigure(
                i,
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
            values=["FIFO", "LRU", "OPTIMAL"],
            state="readonly"
        )

        self.algorithm_menu.pack(
            fill="x",
            pady=(7, 0),
            ipady=3
        )

        # Reference String
        reference_frame = tk.Frame(
            input_frame,
            bg="white"
        )

        reference_frame.grid(
            row=0,
            column=1,
            padx=7,
            sticky="ew"
        )

        tk.Label(
            reference_frame,
            text="Reference String",
            bg="white",
            fg=self.secondary_color,
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        self.reference_entry = ttk.Entry(
            reference_frame,
            textvariable=self.reference_var
        )

        self.reference_entry.pack(
            fill="x",
            pady=(7, 0),
            ipady=3
        )

        self.reference_entry.insert(
            0,
            "7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2"
        )

        # Number of Frames
        frame_input = tk.Frame(
            input_frame,
            bg="white"
        )

        frame_input.grid(
            row=0,
            column=2,
            padx=7,
            sticky="ew"
        )

        tk.Label(
            frame_input,
            text="Number of Frames",
            bg="white",
            fg=self.secondary_color,
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        self.frame_entry = ttk.Entry(
            frame_input,
            textvariable=self.frame_var
        )

        self.frame_entry.pack(
            fill="x",
            pady=(7, 0),
            ipady=3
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
            "Run Simulation",
            self.run_simulation,
            "#16A34A",
            "white"
        ).pack(side="left", padx=(0, 8))

        self.create_button(
            button_frame,
            "Clear All",
            self.clear_all,
            "#E2E8F0",
            self.text_color
        ).pack(side="left", padx=8)

    # ==========================================
    # RESULT SECTION
    # ==========================================

    def create_result_section(self):

        card = self.create_card(self.page, 20)

        card.pack(
            fill="x",
            pady=(0, 16)
        )

        tk.Label(
            card,
            text="Frame Table Visualization",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        tk.Label(
            card,
            text="Track how pages enter and leave memory frames.",
            font=("Arial", 9),
            bg="white",
            fg=self.secondary_color
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        self.result_table = ttk.Treeview(
            card,
            columns=("step", "page", "frame1", "frame2", "frame3",
                     "status", "replaced"),
            show="headings",
            height=10
        )

        self.result_table.pack(
            fill="x"
        )

        self.result_table.tag_configure(
            "hit",
            background="#DCFCE7"
        )

        self.result_table.tag_configure(
            "fault",
            background="#FEE2E2"
        )

        self.result_table.tag_configure(
            "even",
            background="#F8FAFC"
        )

        self.result_table.tag_configure(
            "odd",
            background="white"
        )

        self.table_scrollbar = ttk.Scrollbar(
            card,
            orient="horizontal",
            command=self.result_table.xview
        )

        self.result_table.configure(
            xscrollcommand=self.table_scrollbar.set
        )

        self.table_scrollbar.pack(
            fill="x",
            pady=(5, 0)
        )

        # Initial table headings
        self.configure_result_table(3)

        # Legend
        legend = tk.Frame(
            card,
            bg="white"
        )

        legend.pack(
            anchor="w",
            pady=(15, 0)
        )

        tk.Label(
            legend,
            text="  HIT  ",
            bg="#DCFCE7",
            fg="#166534",
            font=("Arial", 9, "bold"),
            padx=5,
            pady=4
        ).pack(side="left", padx=(0, 10))

        tk.Label(
            legend,
            text="  PAGE FAULT  ",
            bg="#FEE2E2",
            fg="#991B1B",
            font=("Arial", 9, "bold"),
            padx=5,
            pady=4
        ).pack(side="left")

    # ==========================================
    # DYNAMIC TABLE CONFIGURATION
    # ==========================================

    def configure_result_table(self, frame_count):

        columns = (
            "step",
            "page",
            *[f"frame{i+1}" for i in range(frame_count)],
            "status",
            "replaced"
        )

        self.result_table.configure(
            columns=columns
        )

        headings = {
            "step": "Step",
            "page": "Page",
            "status": "Status",
            "replaced": "Replaced Page"
        }

        for i in range(frame_count):

            headings[f"frame{i+1}"] = f"Frame {i+1}"

        for column in columns:

            self.result_table.heading(
                column,
                text=headings[column]
            )

            self.result_table.column(
                column,
                anchor="center",
                width=105,
                minwidth=75
            )

    # ==========================================
    # SUMMARY SECTION
    # ==========================================

    def create_summary_section(self):

        card = self.create_card(self.page, 20)

        card.pack(
            fill="x",
            pady=(0, 10)
        )

        tk.Label(
            card,
            text="Simulation Summary",
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(
            anchor="w",
            pady=(0, 14)
        )

        self.summary_label = tk.Label(
            card,
            text="Run simulation to view the final results.",
            font=("Arial", 10),
            bg="white",
            fg=self.secondary_color,
            justify="left",
            anchor="w"
        )

        self.summary_label.pack(
            anchor="w"
        )

    # ==========================================
    # RUN SIMULATION
    # ==========================================

    def run_simulation(self):

        try:

            reference_text = self.reference_entry.get().strip()

            frame_text = self.frame_entry.get().strip()

            if not reference_text or not frame_text:

                raise ValueError("Please fill in all fields.")

            # Accept comma or space separated values
            reference_text = reference_text.replace(",", " ")

            reference_pages = [
                int(value)
                for value in reference_text.split()
            ]

            frame_count = int(frame_text)

            algorithm = self.algorithm_var.get()

            output = simulate_page_replacement(
                reference_pages,
                frame_count,
                algorithm
            )

            self.reference_pages = reference_pages

            self.show_results(output)

            self.update_stats(output)

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Simulation Error",
                f"Could not run simulation:\n{error}"
            )

    # ==========================================
    # DISPLAY RESULTS
    # ==========================================

    def show_results(self, output):

        for item in self.result_table.get_children():

            self.result_table.delete(item)

        frame_count = output["frame_count"]

        self.configure_result_table(frame_count)

        for index, step in enumerate(output["steps"]):

            values = [
                index + 1,
                step["page"]
            ]

            for frame in step["frames"]:

                values.append(
                    "-" if frame is None else frame
                )

            values.extend([
                step["status"],
                "-" if step["replaced_page"] is None
                else step["replaced_page"]
            ])

            tag = (
                "hit" if step["status"] == "Hit"
                else "fault"
            )

            self.result_table.insert(
                "",
                "end",
                values=tuple(values),
                tags=(tag,)
            )

        self.summary_label.config(
            text=(
                f'Algorithm: {output["algorithm"]}\n'
                f'Total Pages: {output["total_pages"]}\n'
                f'Number of Frames: {output["frame_count"]}\n'
                f'Page Faults: {output["page_faults"]}\n'
                f'Page Hits: {output["page_hits"]}\n'
                f'Hit Ratio: {output["hit_ratio"]:.2f}%\n'
                f'Fault Ratio: {output["fault_ratio"]:.2f}%'
            ),
            fg=self.text_color
        )

    # ==========================================
    # CLEAR ALL
    # ==========================================

    def clear_all(self):

        self.reference_entry.delete(0, tk.END)

        self.frame_entry.delete(0, tk.END)

        self.frame_entry.insert(0, "3")

        self.algorithm_var.set("FIFO")

        self.reference_pages = []

        for item in self.result_table.get_children():

            self.result_table.delete(item)

        self.configure_result_table(3)

        self.summary_label.config(
            text="Run simulation to view the final results.",
            fg=self.secondary_color
        )

        self.update_stats()
