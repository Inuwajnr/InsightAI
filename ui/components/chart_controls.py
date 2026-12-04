from doctest import master

import customtkinter as ctk
from core.accent_manager import AccentManager

class ChartControls(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color="transparent"
        )
        # Load the application's saved accent colour
        app = self.winfo_toplevel()
        accent_name = app.settings_manager.get(
            "accent_colour",
            "Blue"
        )

        self.accent_colour = AccentManager.get_colour(
            accent_name
        )
        self.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        master.grid_rowconfigure(
            0,
            weight=1
        )

        master.grid_columnconfigure(
            0,
            weight=1
        )

        self.grid_columnconfigure(
            0,
            weight=1
        )

        self.grid_columnconfigure(
            1,
            weight=1
        )

        # ==========================================================
        # TITLE
        # ==========================================================

        title = ctk.CTkLabel(
            self,
            text="📊 Chart Controls",
            font=("Arial", 16, "bold")
        )

        title.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            padx=10,
            pady=(6, 6)
        )

        # ==========================================================
        # X AXIS
        # ==========================================================

        ctk.CTkLabel(
            self,
            text="X Axis",
            font=("Arial", 11, "bold")
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=(10, 4),
            pady=(2, 1)
        )

        ctk.CTkLabel(
            self,
            text="Y Axis",
            font=("Arial", 11, "bold")
        ).grid(
            row=1,
            column=1,
            sticky="w",
            padx=(4, 10),
            pady=(2, 1)
        )

        self.x_dropdown = ctk.CTkOptionMenu(
            self,
            values=["Select X"],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon"
        )

        self.x_dropdown.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=(10, 4),
            pady=(0, 5)
        )

        self.y_dropdown = ctk.CTkOptionMenu(
            self,
            values=["Select Y"],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon"
        )

        self.y_dropdown.grid(
            row=2,
            column=1,
            sticky="ew",
            padx=(4, 10),
            pady=(0, 5)
        )

        # ==========================================================
        # CHART TYPE
        # ==========================================================

        ctk.CTkLabel(
            self,
            text="Chart",
            font=("Arial", 11, "bold")
        ).grid(
            row=3,
            column=0,
            sticky="w",
            padx=(10, 4),
            pady=(2, 1)
        )

        ctk.CTkLabel(
            self,
            text="Time Grain",
            font=("Arial", 11, "bold")
        ).grid(
            row=3,
            column=1,
            sticky="w",
            padx=(4, 10),
            pady=(2, 1)
        )

        self.chart_dropdown = ctk.CTkOptionMenu(
            self,
            values=[
                "Bar Chart",
                "Column Chart",
                "Line Chart",
                "Scatter Plot",
                "Pie Chart",
                "Histogram"
            ],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon",
            command=self.update_color_controls
        )

        self.chart_dropdown.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=(10, 4),
            pady=(0, 5)
        )

        self.chart_dropdown.set(
            "Bar Chart"
        )

        self.time_grain_dropdown = ctk.CTkOptionMenu(
            self,
            values=[
                "Auto",
                "Daily",
                "Weekly",
                "Monthly",
                "Quarterly",
                "Yearly"
            ],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon"
        )

        self.time_grain_dropdown.grid(
            row=4,
            column=1,
            sticky="ew",
            padx=(4, 10),
            pady=(0, 5)
        )

        self.time_grain_dropdown.set(
            "Monthly"
        )

        # ==========================================================
        # DATE RANGE
        # ==========================================================

        ctk.CTkLabel(
            self,
            text="Date Range",
            font=("Arial", 11, "bold")
        ).grid(
            row=5,
            column=0,
            sticky="w",
            padx=(10, 4),
            pady=(2, 1)
        )

        ctk.CTkLabel(
            self,
            text="Top",
            font=("Arial", 11, "bold")
        ).grid(
            row=5,
            column=1,
            sticky="w",
            padx=(4, 10),
            pady=(2, 1)
        )

        self.date_range_dropdown = ctk.CTkOptionMenu(
            self,
            values=[
                "All Time",
                "Last 3 Months",
                "Last 6 Months",
                "Last 12 Months"
            ],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon"
        )

        self.date_range_dropdown.grid(
            row=6,
            column=0,
            sticky="ew",
            padx=(10, 4),
            pady=(0, 5)
        )

        self.date_range_dropdown.set(
            "All Time"
        )

        self.top_dropdown = ctk.CTkOptionMenu(
            self,
            values=[
                "5",
                "10",
                "15",
                "20",
                "All"
            ],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon"
        )

        self.top_dropdown.grid(
            row=6,
            column=1,
            sticky="ew",
            padx=(4, 10),
            pady=(0, 5)
        )

        self.top_dropdown.set(
            "10"
        )

        # ==========================================================
        # COLOR
        # ==========================================================

        self.color_label = ctk.CTkLabel(
            self,
            text="Color",
            font=("Arial", 11, "bold")
        )

        self.color_label.grid(
            row=7,
            column=0,
            sticky="w",
            padx=(10, 4),
            pady=(2, 1)
        )

        self.color_dropdown = ctk.CTkOptionMenu(
            self,
            values=[
                "Blue",
                "Green",
                "Red",
                "Orange",
                "Purple",
                "Black",
                "Cyan",
                "Magenta",
                "Yellow",
                "Gray",
                "Brown",
                "Pink",
                "Teal",
                "Lime",
                "Indigo",
                "Violet",
                "Gold",
                "Silver",
                "Maroon",
                "Olive",
                "Navy",
                "Turquoise",
                "Coral",
                "Salmon",
                "Chocolate",
                "Tan",
                "Plum",
                "Lavender",
                "Mint",
                "Peach",
                "Sky Blue",
                "Sea Green",
                "Crimson",
                "Slate Gray",
                "Khaki",
                "Orchid",
                "Periwinkle",
                "Rose",
                "Sienna",
                "Amber",
                "Azure",
                "Emerald",
                "Ruby",
                "Topaz",
                "Cobalt",
                "Jade",
                "Onyx",
                "Pearl"
            ],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon"
        )

        self.color_dropdown.grid(
            row=8,
            column=0,
            sticky="ew",
            padx=(10, 4),
            pady=(0, 5)
        )

        self.color_dropdown.set(
            "Blue"
        )

        # ==========================================================
        # PIE PALETTE
        # ==========================================================

        self.palette_label = ctk.CTkLabel(
            self,
            text="Palette",
            font=("Arial", 11, "bold")
        )

        self.palette_dropdown = ctk.CTkOptionMenu(
            self,
            values=[
                "Default",
                "Ocean",
                "Nature",
                "Warm",
                "Purple",
                "Monochrome",
                "Divine"
            ],
            width=125,
            height=30,
            fg_color=self.accent_colour,
            button_color=self.accent_colour,
            button_hover_color="maroon"
        )

        self.palette_dropdown.grid(
            row=8,
            column=0,
            sticky="ew",
            padx=(10, 4),
            pady=(0, 5)
        )

        self.palette_dropdown.set(
            "Default"
        )

        # ==========================================================
        # BUTTONS
        # ==========================================================

        self.generate_btn = ctk.CTkButton(
            self,
            text="Generate",
            height=32,
            fg_color=self.accent_colour,
            hover_color="maroon"
        )

        self.generate_btn.grid(
            row=9,
            column=0,
            sticky="ew",
            padx=(10, 4),
            pady=(3, 4)
        )

        self.apply_color_btn = ctk.CTkButton(
            self,
            text="Apply Color",
            height=32,
            fg_color=self.accent_colour,
            hover_color="maroon"
        )

        self.apply_color_btn.grid(
            row=9,
            column=1,
            sticky="ew",
            padx=(4, 10),
            pady=(3, 4)
        )

        self.export_btn = ctk.CTkButton(
            self,
            text="Export PNG",
            height=32,
            fg_color=self.accent_colour,
            hover_color="maroon"
        )

        self.export_btn.grid(
            row=10,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=10,
            pady=(0, 6)
        )

        # ==========================================================
        # AI RECOMMENDATION
        # ==========================================================

        recommendation_frame = ctk.CTkFrame(
            self,
            corner_radius=8
        )

        recommendation_frame.grid(
            row=11,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=10,
            pady=(2, 6)
        )

        self.recommendation_title = ctk.CTkLabel(
            recommendation_frame,
            text="💡 AI Recommendation",
            font=("Arial", 12, "bold")
        )

        self.recommendation_title.pack(
            anchor="w",
            padx=8,
            pady=(6, 2)
        )

        self.recommendation_label = ctk.CTkLabel(
            recommendation_frame,
            text=(
                "Upload a dataset to receive "
                "chart recommendations."
            ),
            justify="left",
            anchor="w",
            wraplength=230
        )

        self.recommendation_label.pack(
            fill="x",
            padx=8,
            pady=(0, 6)
        )

        # ==========================================================
        # INITIAL STATE
        # ==========================================================

        self.update_color_controls(
            self.chart_dropdown.get()
        )

    # ==============================================================
    # AI RECOMMENDATION
    # ==============================================================

    def set_recommendation(self, text):

        self.recommendation_label.configure(
            text=text
        )

    # ==============================================================
    # COLOR / PALETTE SWITCHING
    # ==============================================================

    def update_color_controls(self, chart_type):

        if chart_type == "Pie Chart":

            self.color_label.grid_remove()
            self.color_dropdown.grid_remove()

            self.palette_label.grid(
                row=7,
                column=0,
                sticky="w",
                padx=(10, 4),
                pady=(2, 1)
            )

            self.palette_dropdown.grid(
                row=8,
                column=0,
                sticky="ew",
                padx=(10, 4),
                pady=(0, 5)
            )

        else:

            self.palette_label.grid_remove()
            self.palette_dropdown.grid_remove()

            self.color_label.grid(
                row=7,
                column=0,
                sticky="w",
                padx=(10, 4),
                pady=(2, 1)
            )

            self.color_dropdown.grid(
                row=8,
                column=0,
                sticky="ew",
                padx=(10, 4),
                pady=(0, 5)
            )