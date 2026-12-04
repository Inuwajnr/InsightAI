import customtkinter as ctk
from core.accent_manager import AccentManager
from ui.components.kpi_card import KPICard
from ui.components.chart_controls import ChartControls
from ui.components.chart_view import ChartView
from ui.components.smart_kpi_panel import SmartKPIPanel


class Dashboard(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        # ==========================================================
        # DASHBOARD ROOT
        # ==========================================================

        self.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # ==========================================================
        # HEADER
        # ==========================================================

        header_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        header_frame.pack(
            fill="x",
            pady=(5, 8)
        )

        title = ctk.CTkLabel(
            header_frame,
            text="📊 Data Analytics Dashboard",
            font=("Arial", 26, "bold")
        )

        title.pack(
            side="left",
            padx=15
        )

        self.sheet_dropdown = ctk.CTkOptionMenu(
            header_frame,
            values=["No Sheet Loaded"],
            width=220
        )

        self.sheet_dropdown.pack(
            side="right",
            padx=15
        )

        # ==========================================================
        # KPI CARDS
        # ==========================================================

        self.kpi_frame = ctk.CTkFrame(
            self,
            corner_radius=12
        )

        self.kpi_frame.pack(
            fill="x",
            padx=10,
            pady=(0, 10)
        )

        self.rows_card = KPICard(
            self.kpi_frame,
            title="Rows",
            icon="📄",
            accent=AccentManager.get_colour(
                self.master.settings_manager.get("accent_colour", "Blue")
            )
        )

        self.rows_card.pack(
            side="left",
            padx=10,
            pady=10
        )

        self.columns_card = KPICard(
            self.kpi_frame,
            title="Columns",
            icon="📋",
            accent=AccentManager.get_colour(
                self.master.settings_manager.get("accent_colour", "Blue")
            )
        )

        self.columns_card.pack(
            side="left",
            padx=10,
            pady=10
        )

        self.missing_card = KPICard(
            self.kpi_frame,
            title="Missing",
            icon="⚠️",
            accent=AccentManager.get_colour(
                self.master.settings_manager.get("accent_colour", "Blue")
            )
        )

        self.missing_card.pack(
            side="left",
            padx=10,
            pady=10
        )

        self.memory_card = KPICard(
            self.kpi_frame,
            title="Memory",
            icon="💾",
            accent=AccentManager.get_colour(
                self.master.settings_manager.get("accent_colour", "Blue")
            )
        )

        self.memory_card.pack(
            side="left",
            padx=10,
            pady=10
        )

        # ==========================================================
        # SMART KPI ENGINE
        # ==========================================================
        #
        # Keep the object available so existing app.py code that
        # references dashboard.smart_kpi_panel continues to work.
        #
        # We intentionally do NOT pack it into the dashboard because
        # its visual KPI cards include metrics such as Average Age,
        # which we do not want in the main KPI area.
        # ==========================================================

        self.smart_kpi_panel = SmartKPIPanel(
            self
        )

        # ==========================================================
        # MAIN ANALYTICS WORKSPACE
        # ==========================================================

        workspace = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        workspace.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 8)
        )

        # Left = large chart
        # Right = controls + profile + quality

        workspace.grid_columnconfigure(
            0,
            weight=7,
            uniform="workspace"
        )

        workspace.grid_columnconfigure(
            1,
            weight=3,
            uniform="workspace"
        )

        workspace.grid_rowconfigure(
            0,
            weight=1
        )

        # ==========================================================
        # LEFT SIDE — LARGE CHART
        # ==========================================================

        chart_container = ctk.CTkFrame(
            workspace,
            corner_radius=12
        )

        chart_container.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 8)
        )

        chart_container.grid_rowconfigure(
            0,
            weight=1
        )

        chart_container.grid_columnconfigure(
            0,
            weight=1
        )

        self.chart_view = ChartView(
            chart_container
        )

        self.chart_view.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        # ==========================================================
        # RIGHT SIDE — ANALYTICS PANEL
        # ==========================================================

        right_panel = ctk.CTkFrame(
            workspace,
            corner_radius=12
        )

        right_panel.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        right_panel.grid_columnconfigure(
            0,
            weight=0        )

        # Controls
        right_panel.grid_rowconfigure(
            1,
            weight=1
        )

        # ==========================================================
        # CHART CONTROLS
        # ==========================================================

        controls_frame = ctk.CTkFrame(
            right_panel,
            corner_radius=10,
            height=260
        )

        controls_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=8,
            pady=(8, 6)
        )

        self.chart_controls = ChartControls(
            controls_frame
        )