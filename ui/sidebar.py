import customtkinter as ctk

from core.accent_manager import AccentManager


class Sidebar(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            width=250
        )

        accent_name = master.settings_manager.get(
            "accent_colour",
            "Blue"
        )

        self.accent_colour = AccentManager.get_colour(
            accent_name
        )

        self.pack(
            side="left",
            fill="y"
        )

        # =====================================
        # Logo / Title
        # =====================================

        title = ctk.CTkLabel(
            self,
            text="InsightAI Offline",
            font=("Arial", 22, "bold")
        )

        title.pack(
            pady=20
        )

        # =====================================
        # Upload Dataset
        # =====================================

        self.upload_btn = ctk.CTkButton(
            self,
            text="📂 Upload Dataset",
            command=master.upload_file,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour,
        )

        self.upload_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Merge Data
        # =====================================

        self.merge_btn = ctk.CTkButton(
            self,
            text="🔗 Merge Data",
            command=master.open_merge_panel,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.merge_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Clean Data
        # =====================================

        self.clean_btn = ctk.CTkButton(
            self,
            text="🧹 Clean Data",
            command=master.clean_data,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.clean_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Dataset Statistics
        # =====================================

        self.statistics_btn = ctk.CTkButton(
            self,
            text="📈 Statistics",
            command=master.show_statistics,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.statistics_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        self.correlation_btn = ctk.CTkButton(
            self,
            text="🔥 Correlation",
            command=master.show_correlation,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.correlation_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Pivot Table
        # =====================================

        self.pivot_btn = ctk.CTkButton(
            self,
            text="📑 Pivot Table",
            command=master.show_pivot,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.pivot_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Data Analysis
        # =====================================

        self.analysis_btn = ctk.CTkButton(
            self,
            text="📊 Data Analysis",
            command=master.show_data_analysis,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.analysis_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Document Assistant
        # =====================================

        self.docs_btn = ctk.CTkButton(
            self,
            text="📄 Document Assistant",
            command=master.show_document_assistant,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.docs_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # AI Chat
        # =====================================

        self.chat_btn = ctk.CTkButton(
            self,
            text="🤖 AI Chat",
            command=master.show_ai_chat,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.chat_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Spacer
        # =====================================

        ctk.CTkLabel(
            self,
            text=""
        ).pack(
            expand=True
        )

        # =====================================
        # Settings Button
        # =====================================

        self.settings_btn = ctk.CTkButton(
            self,
            text="⚙️ Settings",
            command=master.open_settings,
            height=40,
            corner_radius=8,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.settings_btn.pack(
            fill="x",
            padx=10,
            pady=5
        )

        # =====================================
        # Licence Information
        # =====================================

        self.licence_btn = ctk.CTkButton(
            self,
            text="🔐 Licence Information",
            command=master.open_licence_info,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.licence_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # About
        # =====================================

        self.about_btn = ctk.CTkButton(
            self,
            text="ℹ️ About",
            command=master.open_about,
            fg_color=self.accent_colour,
            hover_color=self.accent_colour
        )

        self.about_btn.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # =====================================
        # Version
        # =====================================

        version = ctk.CTkLabel(
            self,
            text="InsightAI v1.0",
            font=("Arial", 11)
        )

        version.pack(
            pady=15
        )