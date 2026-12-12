
import tkinter as tk
from gui.cpu_scheduling_page import CPUSchedulingPage


class Dashboard:

    def __init__(self, root):

        self.root = root
        self.root.title("Mini OS Simulator")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        # Application colors
        self.bg_color = "#F4F7FB"
        self.sidebar_color = "#172B4D"
        self.primary_color = "#2563EB"
        self.text_color = "#1E293B"

        self.root.configure(bg=self.bg_color)

        # Store navigation buttons
        self.nav_buttons = {}

        # Create layout
        self.create_sidebar()
        self.create_main_content()

        # Open dashboard by default
        self.show_dashboard()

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

        # Navigation menu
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
                cursor="hand2",
                command=lambda name=item: self.navigate(name)
            )

            button.pack(fill="x", padx=12, pady=3)

            self.nav_buttons[item] = button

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

    def navigate(self, page):

        # Reset all navigation buttons
        for name, button in self.nav_buttons.items():

            button.configure(bg=self.sidebar_color)

        # Highlight selected button
        self.nav_buttons[page].configure(
            bg=self.primary_color
        )

        # Show selected page
        if page == "Dashboard":
            self.show_dashboard()

        else:
            self.show_module_page(page)

    def clear_main_frame(self):

        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_dashboard(self):

        self.clear_main_frame()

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

    
    def show_module_page(self, page):

        self.clear_main_frame()

        if page == "Memory Management":

            from gui.memory_management_page import MemoryManagementPage

            memory_page = MemoryManagementPage(
                self.main_frame
            )

            memory_page.pack(
                fill="both",
                expand=True
            )

        elif page == "CPU Scheduling":

            from gui.cpu_scheduling_page import CPUSchedulingPage

            cpu_page = CPUSchedulingPage(
                self.main_frame
            )

            cpu_page.pack(
                fill="both",
                expand=True
            )


        elif page == "Page Replacement":

            from gui.page_replacement_page import PageReplacementPage

            page_replacement = PageReplacementPage(
                self.main_frame
            )

            page_replacement.pack(
                fill="both",
                expand=True
            )


        else:

            header = tk.Label(
                self.main_frame,
                text=page,
                font=("Arial", 24, "bold"),
                fg=self.text_color,
                bg=self.bg_color
            )

            header.pack(anchor="w")

            description = tk.Label(
                self.main_frame,
                text="This module is currently under development.",
                font=("Arial", 12),
                fg="#64748B",
                bg=self.bg_color
            )

            description.pack(anchor="w", pady=15)

