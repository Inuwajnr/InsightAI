import customtkinter as ctk
from tkinter import filedialog, messagebox
from core.accent_manager import AccentManager

from core.settings_manager import SettingsManager


class SettingsPage(ctk.CTkFrame):
    """Settings interface for InsightAI Offline."""

    def __init__(self, master, app=None, **kwargs):
        super().__init__(master, **kwargs)

        self.app = app
        self.settings_manager = SettingsManager()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.heading = ctk.CTkLabel(
            self,
            text="Settings",
            font=ctk.CTkFont(size=26, weight="bold"),
        )
        self.heading.grid(
            row=0,
            column=0,
            padx=25,
            pady=(20, 5),
            sticky="w",
        )

        self.settings_frame = ctk.CTkScrollableFrame(self)
        self.settings_frame.grid(
            row=1,
            column=0,
            padx=20,
            pady=15,
            sticky="nsew",
        )
        self.settings_frame.grid_columnconfigure(0, weight=1)

        self._build_appearance_section()
        self._build_accent_section()
        self._build_data_section()
        self._build_export_section()
        self._build_session_section()
        self._build_performance_section()
        self._build_privacy_section()
        self._build_about_section()
        self._build_reset_section()
        self._build_close_section()

        self._load_saved_settings()

    def _add_section(self, title, description):
        section = ctk.CTkFrame(self.settings_frame)
        section.pack(fill="x", padx=5, pady=8)

        ctk.CTkLabel(
            section,
            text=title,
            font=ctk.CTkFont(size=17, weight="bold"),
        ).pack(anchor="w", padx=15, pady=(12, 3))

        ctk.CTkLabel(
            section,
            text=description,
            font=ctk.CTkFont(size=12),
            wraplength=650,
            justify="left",
        ).pack(anchor="w", padx=15, pady=(0, 10))

        return section

    def _build_appearance_section(self):
        section = self._add_section(
            "1. Appearance",
            "Choose how InsightAI looks on your computer.",
        )

        self.appearance_var = ctk.StringVar(value="System")

        ctk.CTkOptionMenu(
            section,
            values=["System", "Light", "Dark"],
            variable=self.appearance_var,
            command=self._change_appearance,
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _build_accent_section(self):
        section = self._add_section(
            "2. Accent Colour",
            "Choose the interface colour theme.",
        )

        self.accent_var = ctk.StringVar(value="blue")

        self.accent_var = ctk.StringVar(value="Blue")

        self.accent_var = ctk.StringVar(
            value=self.settings_manager.get("accent_colour", "Blue")
        )
        ctk.CTkOptionMenu(
            section,
            values=AccentManager.get_names(),
            variable=self.accent_var,
            command=self._change_accent,
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _build_data_section(self):
        section = self._add_section(
            "3. Data Preferences",
            "Configure the default number of rows shown in previews.",
        )

        self.preview_rows_var = ctk.StringVar(value="100")

        ctk.CTkLabel(
            section,
            text="Default preview rows:",
        ).pack(anchor="w", padx=15)

        ctk.CTkOptionMenu(
            section,
            values=["50", "100", "250", "500"],
            variable=self.preview_rows_var,
            command=self._save_data_preferences,
        ).pack(anchor="w", padx=15, pady=(5, 15))

    def _build_export_section(self):
        section = self._add_section(
            "4. Export Preferences",
            "Choose your preferred export format and output folder.",
        )

        self.export_format_var = ctk.StringVar(value="CSV")

        ctk.CTkLabel(
            section,
            text="Default export format:",
        ).pack(anchor="w", padx=15)

        ctk.CTkOptionMenu(
            section,
            values=["CSV", "Excel"],
            variable=self.export_format_var,
            command=self._save_export_preferences,
        ).pack(anchor="w", padx=15, pady=(5, 10))

        self.output_folder_var = ctk.StringVar(value="")

        self.output_folder_label = ctk.CTkLabel(
            section,
            text="Output folder: Not selected",
            wraplength=650,
            justify="left",
        )
        self.output_folder_label.pack(
            anchor="w",
            padx=15,
            pady=(0, 5),
        )

        ctk.CTkButton(
            section,
            text="Choose Output Folder",
            command=self._choose_output_folder,
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _build_session_section(self):
        section = self._add_section(
            "5. Session Management",
            "Choose whether to restore the previous session.",
        )

        self.restore_session_var = ctk.BooleanVar(value=False)

        ctk.CTkCheckBox(
            section,
            text="Restore the previous session on startup",
            variable=self.restore_session_var,
            command=self._save_session_preferences,
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _build_performance_section(self):
        section = self._add_section(
            "6. Performance",
            "Use smaller previews to help manage memory on large datasets.",
        )

        self.large_dataset_var = ctk.BooleanVar(value=True)

        ctk.CTkCheckBox(
            section,
            text="Use memory-conscious dataset previews",
            variable=self.large_dataset_var,
            command=self._save_performance_preferences,
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _build_privacy_section(self):
        section = self._add_section(
            "7. Privacy & Offline Mode",
            "InsightAI is designed for local, offline-first data analysis.",
        )

        ctk.CTkLabel(
            section,
            text=(
                "Settings are stored locally on this computer. "
                "This page does not upload your datasets."
            ),
            wraplength=650,
            justify="left",
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _build_about_section(self):
        section = self._add_section(
            "8. About InsightAI",
            "InsightAI Offline is a desktop application for data analysis "
            "and visualization.",
        )

        ctk.CTkLabel(
            section,
            text="Version: 1.0",
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _build_reset_section(self):
        section = self._add_section(
            "9. Reset Settings",
            "Restore default preferences without deleting datasets.",
        )

        ctk.CTkButton(
            section,
            text="Reset Settings",
            fg_color="#B22222",
            hover_color="#8B0000",
            command=self.reset_settings,
        ).pack(anchor="w", padx=15, pady=(0, 15))

    def _load_saved_settings(self):
        settings = self.settings_manager.settings

        self.appearance_var.set(settings.get("appearance", "System"))
        self.accent_var.set(settings.get("accent_colour", "blue"))

        data_settings = self.settings_manager.get_section("data")
        preview_rows = data_settings.get("preview_rows", 100)
        if str(preview_rows) not in ["50", "100", "250", "500"]:
            preview_rows = 100
        self.preview_rows_var.set(str(preview_rows))

        export_settings = self.settings_manager.get_section("export")
        export_format = export_settings.get("format", "CSV")
        if export_format not in ["CSV", "Excel"]:
            export_format = "CSV"
        self.export_format_var.set(export_format)

        output_folder = export_settings.get("output_folder", "")
        self.output_folder_var.set(output_folder)
        self._update_output_folder_label()

        session_settings = self.settings_manager.get_section("session")
        self.restore_session_var.set(
            bool(session_settings.get("restore_previous_session", False))
        )

        performance_settings = self.settings_manager.get_section("performance")
        self.large_dataset_var.set(
            bool(performance_settings.get("memory_conscious_previews", True))
        )

        ctk.set_appearance_mode(self.appearance_var.get())

    def _change_appearance(self, value):
        self.settings_manager.set("appearance", value)
        ctk.set_appearance_mode(value)


    
    def _change_accent(self, value):
        if value not in AccentManager.ACCENT_COLOURS:
            messagebox.showerror(
                "Invalid Accent Colour",
                "Please select a supported accent colour."
            )
            return

        try:
            self.settings_manager.set("accent_colour", value)

            colour = AccentManager.get_colour(value)

            messagebox.showinfo(
                "Accent Colour",
                f"{value} ({colour}) has been saved successfully.\n\n"
                "Your preference will be applied to the interface "
                "in the next step."
            )

        except (OSError, ValueError) as error:
            messagebox.showerror(
                "Save Failed",
                f"Could not save your accent colour preference:\n{error}"
            )

    def _save_data_preferences(self, _value=None):
        try:
            rows = int(self.preview_rows_var.get())
            if rows not in [50, 100, 250, 500]:
                raise ValueError

            self.settings_manager.update_section(
                "data",
                {"preview_rows": rows},
            )
        except (ValueError, TypeError):
            messagebox.showerror(
                "Invalid Setting",
                "Select a valid preview row limit.",
            )

    def _save_export_preferences(self, _value=None):
        export_format = self.export_format_var.get()

        if export_format not in ["CSV", "Excel"]:
            messagebox.showerror(
                "Invalid Setting",
                "Select CSV or Excel.",
            )
            return

        self.settings_manager.update_section(
            "export",
            {"format": export_format},
        )

    def _choose_output_folder(self):
        folder = filedialog.askdirectory(
            title="Choose Default Export Folder",
        )

        if not folder:
            return

        self.output_folder_var.set(folder)
        self._update_output_folder_label()

        self.settings_manager.update_section(
            "export",
            {"output_folder": folder},
        )

    def _update_output_folder_label(self):
        folder = self.output_folder_var.get()
        display_text = folder if folder else "Not selected"

        self.output_folder_label.configure(
            text=f"Output folder: {display_text}",
        )

    def _save_session_preferences(self):
        self.settings_manager.update_section(
            "session",
            {
                "restore_previous_session": bool(
                    self.restore_session_var.get()
                )
            },
        )

    def _save_performance_preferences(self):
        self.settings_manager.update_section(
            "performance",
            {
                "memory_conscious_previews": bool(
                    self.large_dataset_var.get()
                )
            },
        )  

    def reset_settings(self):
        confirmed = messagebox.askyesno(
            "Reset Settings",
            "Restore all settings to their defaults?\n\n"
            "Your datasets and other files will not be deleted.",
        )

        if not confirmed:
            return

        try:
            self.settings_manager.reset_settings()
            self._load_saved_settings()

            messagebox.showinfo(
                "Settings Reset",
                "Settings have been restored to their defaults.",
            )

        except OSError as error:
            messagebox.showerror(
                "Reset Failed",
                f"Could not save the default settings:\n{error}",
            )
    

    def _build_close_section(self):
        section = ctk.CTkFrame(
            self.settings_frame,
            fg_color="transparent"
        )
        section.pack(
            fill="x",
            padx=5,
            pady=(10, 20)
        )

        self.close_button = ctk.CTkButton(
            section,
            text="Close Settings",
            width=150,
            height=38,
            command=self._close_settings
        )
        self.close_button.pack(
            side="right",
            padx=10,
            pady=5
        )

    def _close_settings(self):
        """Return to the Dashboard without closing the application."""

        if self.app:
            self.app.show_dashboard()

