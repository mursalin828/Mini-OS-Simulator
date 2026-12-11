
import tkinter as tk
from tkinter import ttk


class Dashboard:

    def __init__(self, root):

        self.root = root
        self.root.title("Mini OS Simulator")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        # Application colors
        self.bg_color = "#F4F7FB"
        self.sidebar_color = "#676721"
        self.primary_color = "#B8E054"
        self.text_color = "#D3C956"

        self.root.configure(bg=self.bg_color)

        # Create main layout
        self.create_sidebar()
        self.create_main_content()

    def create_sidebar(self):

        self.sidebar = tk.Frame(
            self.root,
            bg=self.sidebar_color,
            width=230
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Application title
        title = tk.Label(
            self.sidebar,
            text="MINI OS",
            font=("Arial", 22, "bold"),
            fg="white",
            bg=self.sidebar_color
        )
        title.pack(pady=(35, 5))

        subtitle = tk.Label(
            self.sidebar,
            text="Operating System Simulator",
            font=("Arial", 9),
            fg="#CBD5E1",
            bg=self.sidebar_color
        )
        subtitle.pack(pady=(0, 35))

        # Navigation buttons
        menu_items = [
            "Dashboard",
            "CPU Scheduling",
            "Memory Management",
            "Page Replacement"
        ]

        for item in menu_items:

            button = tk.Button(
                self.sidebar,
                text="   " + item,
                font=("Arial", 11),
                fg="white",
                bg=self.sidebar_color,
                activebackground=self.primary_color,
                activeforeground="white",
                relief="flat",
                anchor="w",
                padx=15,
                pady=14,
                cursor="hand2"
            )

            button.pack(fill="x", padx=12, pady=3)

    def create_main_content(self):

        self.main_frame = tk.Frame(
            self.root,
            bg=self.bg_color
        )

        self.main_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        # Header
        header = tk.Label(
            self.main_frame,
            text="Dashboard Overview",
            font=("Arial", 24, "bold"),
            fg=self.text_color,
            bg=self.bg_color
        )

        header.pack(anchor="w")

        description = tk.Label(
            self.main_frame,
            text="Welcome to Mini Operating System Simulator",
            font=("Arial", 11),
            fg="#64748B",
            bg=self.bg_color
        )

        description.pack(anchor="w", pady=(5, 30))

        # Module cards
        self.create_module_card(
            "CPU Scheduling",
            "FCFS and SJF Algorithms",
            "01"
        )

        self.create_module_card(
            "Memory Management",
            "First Fit and Best Fit",
            "02"
        )

        self.create_module_card(
            "Page Replacement",
            "FIFO, LRU and Optimal",
            "03"
        )

    def create_module_card(self, title, description, number):

        card = tk.Frame(
            self.main_frame,
            bg="white",
            padx=25,
            pady=20,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        card.pack(fill="x", pady=10)

        number_label = tk.Label(
            card,
            text=number,
            font=("Arial", 20, "bold"),
            fg=self.primary_color,
            bg="white"
        )

        number_label.pack(side="left", padx=(0, 25))

        text_frame = tk.Frame(card, bg="white")
        text_frame.pack(side="left", fill="x")

        title_label = tk.Label(
            text_frame,
            text=title,
            font=("Arial", 15, "bold"),
            fg=self.text_color,
            bg="white"
        )

        title_label.pack(anchor="w")

        description_label = tk.Label(
            text_frame,
            text=description,
            font=("Arial", 10),
            fg="#64748B",
            bg="white"
        )

        description_label.pack(anchor="w", pady=(5, 0))
