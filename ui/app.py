import os
import sys
import customtkinter as ctk
from tkinter import filedialog, messagebox
from data.analyzer import DataAnalyzer
from data.cleaning import DataCleaner
from data.statistics import StatisticsEngine
from data.charts import ChartGenerator
from data.correlation import CorrelationAnalyzer
from ui.components.merge_panel import MergePanel
from core.merge_engine import MergeEngine
from core.settings_manager import SettingsManager
from ui.components.pivot_window import PivotWindow
from ui.components.correlation_window import CorrelationWindow
from ui.components.data_analysis_panel import DataAnalysisPanel
import pandas as pd
from data.smart_kpi import SmartKPIEngine
from data.pivot import PivotEngine
from ui.components.statistics_panel import StatisticsPanel
from ui.components.document_assistant_panel import DocumentAssistantPanel
from analysis import DataAnalysisEngine
from ui.sidebar import Sidebar
from ui.components.ai_chat_panel import AIChatPanel
from ui.pages.dashboard import Dashboard
from ui.pages.settings import SettingsPage
from ui.components.about_window import AboutWindow
from ui.pages.licence_info import LicenceInfoWindow


def resource_path(relative_path):
    """Get the correct resource path for development and PyInstaller."""
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

    return os.path.join(base_path, relative_path)

class InsightAIApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.iconbitmap(
            resource_path(r"assets\insightai.ico")
        )

        # =====================================
        # Window
        # =====================================

        self.title("InsightAI Offline")
        self.geometry("1400x800")


        # Load saved application preferences
        self.settings_manager = SettingsManager()

        saved_appearance = self.settings_manager.get(
            "appearance", "System"
        )

        # Custom accent colours are applied separately.
        # Keep CustomTkinter's built-in theme as the base theme.
        ctk.set_appearance_mode(saved_appearance)
        ctk.set_default_color_theme("blue")

        # =====================================
        # Engines
        # =====================================

        self.datasets = {}
        self.analyzer = DataAnalyzer()
        self.cleaner = DataCleaner()
        self.statistics = StatisticsEngine()
        self.correlation = CorrelationAnalyzer()
        self.chart_generator = ChartGenerator()
        self.merge_engine = MergeEngine()
        self.pivot_engine = PivotEngine()
        self.smart_kpi = SmartKPIEngine()
        self.analysis = DataAnalysisEngine()
        

        # =====================================
        # Current Dataset
        # =====================================

        self.current_file = None
        self.current_df = None

        # =====================================
        # UI
        # =====================================

        self.sidebar = Sidebar(self)
        self.dashboard = Dashboard(self)

        # =====================================
        # Connect Buttons
        # =====================================

        self.dashboard.chart_controls.generate_btn.configure(
            command=self.generate_chart
        )

        self.dashboard.chart_controls.export_btn.configure(
            command=self.export_chart
        )

        self.dashboard.chart_controls.apply_color_btn.configure(
            command=self.apply_chart_color
        )
    # ==================================
    # Display Pivot Table
    # ==================================

    def display_pivot(self, pivot_df):

        self.result_box.configure(state="normal")

        self.result_box.delete("1.0", "end")

        self.result_box.insert(
            "1.0",
            pivot_df.to_string(index=False)
        )

        self.result_box.configure(state="disabled")


    # ======================================================
    # Show Pivot Table Builder
    # ======================================================

    def show_pivot(self):

        if self.current_df is None:

            messagebox.showwarning(
                "No Dataset",
                "Please upload a dataset first."
            )
            return

        PivotWindow(
            self,
            self.current_df,
            self.pivot_engine
        )

    def open_about(self):
        AboutWindow(self)


    def open_licence_info(self):
        """Display the saved licence information."""
        LicenceInfoWindow(self)

    # ======================================================
    # Upload Dataset
    # ======================================================

    def upload_file(self):

        file_path = filedialog.askopenfilename(
            filetypes=[
                ("Excel Files", "*.xlsx"),
                ("CSV Files", "*.csv")
            ]
        )

        if not file_path:
            return

        self.current_file = file_path

        try:

            if file_path.lower().endswith(".csv"):

                self.dashboard.sheet_dropdown.configure(
                    values=["CSV File"]
                )

                self.dashboard.sheet_dropdown.set(
                    "CSV File"
                )

                self.load_selected_sheet(None)

            else:

                sheets = self.analyzer.get_sheet_names(
                    file_path
                )

                self.dashboard.sheet_dropdown.configure(
                    values=sheets,
                    command=self.load_selected_sheet
                )

                self.dashboard.sheet_dropdown.set(
                    sheets[0]
                )

                self.load_selected_sheet(
                    sheets[0]
                )

        except Exception as e:

            messagebox.showerror(
                "Upload Error",
                str(e)
            )

    # ======================================================
    # Load Worksheet
    # ======================================================

    def load_selected_sheet(self, sheet_name):

        # =====================================
        # Load Dataset
        # =====================================

        self.current_df = self.analyzer.load_file(
            self.current_file,
            sheet_name
        )
        import os

        dataset_name = os.path.splitext(
            os.path.basename(self.current_file)
        )[0]

        if sheet_name:
            dataset_name = f"{dataset_name} - {sheet_name}"

        self.datasets[dataset_name] = self.current_df

        self.current_dataset_name = dataset_name


        print("\n========== DATASETS ==========")

        for name in self.datasets:
            print(name)

        # =====================================
        # Dataset Summary
        # =====================================

        self.refresh_dashboard()

        # =====================================
        # Populate Chart Controls
        # =====================================

        controls = self.dashboard.chart_controls

        all_columns = list(self.current_df.columns)

        numeric_columns = self.analyzer.get_numeric_columns(
            self.current_df
        )

        categorical_columns = self.analyzer.get_categorical_columns(
            self.current_df
        )

        controls.x_dropdown.configure(
            values=all_columns
        )

        controls.y_dropdown.configure(
            values=all_columns
        )

        # Smart Default Selection

        if categorical_columns:
            controls.x_dropdown.set(
                categorical_columns[0]
            )
        else:
            controls.x_dropdown.set(
                all_columns[0]
            )

        if numeric_columns:
            controls.y_dropdown.set(
                numeric_columns[0]
            )
        else:
            controls.y_dropdown.set(
                all_columns[0]
            )

        controls.chart_dropdown.set(
            "Bar Chart"
        )

        controls.set_recommendation(
            f"Recommended: Bar Chart ({controls.y_dropdown.get()} by {controls.x_dropdown.get()})"
        )

        # =====================================
        # Status
        # =====================================

      
    # ======================================================
    # Generate Chart
    # ======================================================

    def generate_chart(self):

        if self.current_df is None:

            messagebox.showwarning(
                "No Dataset",
                "Please upload a dataset first."
            )

            return

        controls = self.dashboard.chart_controls

        chart = controls.chart_dropdown.get()
        x_col = controls.x_dropdown.get()
        y_col = controls.y_dropdown.get()
        top_n = controls.top_dropdown.get()

        # ==============================================
        # Validate selections
        # ==============================================

        if x_col == "Select X":

            messagebox.showwarning(
                "Chart Selection",
                "Please select an X Axis column."
            )

            return

        if chart != "Histogram" and y_col == "Select Y":

            messagebox.showwarning(
                "Chart Selection",
                "Please select a Y Axis column."
            )

            return

        # ==============================================
        # Chart Data
        # ==============================================

        chart_df = self.current_df.copy()

        # ==============================================
        # Date Trend Settings
        # ==============================================

        time_grain = "Monthly"
        date_range = "All Time"

        if hasattr(controls, "time_grain_dropdown"):

            time_grain = (
                controls.time_grain_dropdown.get()
            )

        if hasattr(controls, "date_range_dropdown"):

            date_range = (
                controls.date_range_dropdown.get()
            )

        # ==============================================
        # Detect Date-Based Line Chart
        # ==============================================

        is_date_line_chart = (
            chart == "Line Chart"
            and pd.api.types.is_datetime64_any_dtype(
                chart_df[x_col]
            )
        )

        # ==============================================
        # Prepare Date-Based Trend
        # ==============================================

        if is_date_line_chart:

            try:

                # ------------------------------------------
                # Make sure Y is numeric
                # ------------------------------------------

                chart_df[y_col] = pd.to_numeric(
                    chart_df[y_col],
                    errors="coerce"
                )

                chart_df = chart_df.dropna(
                    subset=[x_col, y_col]
                )

                if chart_df.empty:

                    messagebox.showwarning(
                        "Chart Data",
                        "There is no valid data available "
                        "for the selected date and value columns."
                    )

                    return

                # ------------------------------------------
                # Sort by date
                # ------------------------------------------

                chart_df = chart_df.sort_values(
                    by=x_col
                )

                # ------------------------------------------
                # Date Range
                # ------------------------------------------

                if date_range != "All Time":

                    latest_date = chart_df[x_col].max()

                    if date_range == "Last 3 Months":

                        start_date = (
                            latest_date
                            - pd.DateOffset(months=3)
                        )

                    elif date_range == "Last 6 Months":

                        start_date = (
                            latest_date
                            - pd.DateOffset(months=6)
                        )

                    elif date_range == "Last 12 Months":

                        start_date = (
                            latest_date
                            - pd.DateOffset(months=12)
                        )

                    else:

                        start_date = None

                    if start_date is not None:

                        chart_df = chart_df[
                            chart_df[x_col] >= start_date
                        ]

                # ------------------------------------------
                # Determine Time Grain
                # ------------------------------------------

                if time_grain == "Auto":

                    date_span = (
                        chart_df[x_col].max()
                        - chart_df[x_col].min()
                    ).days

                    if date_span <= 31:

                        time_grain = "Daily"

                    elif date_span <= 90:

                        time_grain = "Weekly"

                    elif date_span <= 730:

                        time_grain = "Monthly"

                    else:

                        time_grain = "Yearly"

                # ------------------------------------------
                # Create Period
                # ------------------------------------------

                if time_grain == "Daily":

                    chart_df["_period"] = (
                        chart_df[x_col]
                        .dt.floor("D")
                    )

                elif time_grain == "Weekly":

                    chart_df["_period"] = (
                        chart_df[x_col]
                        .dt.to_period("W")
                        .dt.start_time
                    )

                elif time_grain == "Monthly":

                    chart_df["_period"] = (
                        chart_df[x_col]
                        .dt.to_period("M")
                        .dt.start_time
                    )

                elif time_grain == "Quarterly":

                    chart_df["_period"] = (
                        chart_df[x_col]
                        .dt.to_period("Q")
                        .dt.start_time
                    )

                elif time_grain == "Yearly":

                    chart_df["_period"] = (
                        chart_df[x_col]
                        .dt.to_period("Y")
                        .dt.start_time
                    )

                # ------------------------------------------
                # Aggregate
                # ------------------------------------------

                chart_df = (
                    chart_df
                    .groupby("_period", as_index=False)[y_col]
                    .sum()
                )

                chart_df = chart_df.rename(
                    columns={
                        "_period": x_col
                    }
                )

                # ------------------------------------------
                # Date charts use the complete trend
                # ------------------------------------------

                top_n = "All"

            except Exception as e:

                messagebox.showerror(
                    "Date Trend Error",
                    str(e)
                )

                return

        # ==============================================
        # Debug Information
        # ==============================================

        print("\n==============================")
        print("Chart Type :", chart)
        print("X Column   :", x_col)
        print("Y Column   :", y_col)

        if is_date_line_chart:

            print("Time Grain :", time_grain)
            print("Date Range :", date_range)

        print("==============================")

        # ==============================================
        # Draw Chart
        # ==============================================

        chart_view = self.dashboard.chart_view

        chart_view.clear()

        try:

            if chart == "Bar Chart":

                self.chart_generator.bar_chart(
                    chart_view.ax,
                    chart_df,
                    x_col,
                    y_col,
                    top_n
                )

            elif chart == "Column Chart":

                self.chart_generator.column_chart(
                    chart_view.ax,
                    chart_df,
                    x_col,
                    y_col,
                    top_n
                )

            elif chart == "Line Chart":

                self.chart_generator.line_chart(
                    chart_view.ax,
                    chart_df,
                    x_col,
                    y_col,
                    top_n
                )

            elif chart == "Scatter Plot":

                self.chart_generator.scatter_plot(
                    chart_view.ax,
                    chart_df,
                    x_col,
                    y_col
                )

            elif chart == "Pie Chart":

                self.chart_generator.pie_chart(
                    chart_view.ax,
                    chart_df,
                    x_col
                )

            elif chart == "Histogram":

                self.chart_generator.histogram(
                    chart_view.ax,
                    chart_df,
                    x_col
                )

            chart_view.draw()


        except Exception as e:

            messagebox.showerror(
                "Chart Error",
                str(e)
            )
    # ======================================================
    # Export Current Chart
    # ======================================================

    def export_chart(self):

        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png")
            ]
        )

        if not filename:
            return

        try:

            self.dashboard.chart_view.save_chart(
                filename
            )

            messagebox.showinfo(
                "Export Complete",
                "Chart exported successfully."
            )

        except Exception as e:

            messagebox.showerror(
                "Export Error",
                str(e)
            )
    def apply_chart_color(self):

        if self.current_df is None:
            messagebox.showwarning(
                "No Dataset",
                "Please upload a dataset first."
            )
            return

        controls = self.dashboard.chart_controls

        color_name = controls.color_dropdown.get()

        color_map = {
            "Blue": "#3B82F6",
            "Green": "#22C55E",
            "Red": "#EF4444",
            "Orange": "#F97316",
            "Purple": "#8B5CF6",
            "Black": "#111827",
            "Cyan": "#06B6D4",
            "Magenta": "#D946EF",
            "Yellow": "#EAB308",
            "Gray": "#6B7280",
            "Brown": "#A16207",
            "Pink": "#EC4899",
            "Teal": "#14B8A6",
            "Lime": "#84CC16",
            "Indigo": "#4F46E5",
            "Violet": "#7C3AED",
            "Gold": "#FFD700",
            "Silver": "#C0C0C0",
            "Maroon": "#800000",
            "Olive": "#808000",
            "Navy": "#000080",
            "Turquoise": "#40E0D0",
            "Coral": "#FF7F50",
            "Salmon": "#FA8072",
            "Chocolate": "#D2691E",
            "Tan": "#D2B48C",
            "Plum": "#DDA0DD",
            "Lavender": "#E6E6FA",
            "Mint": "#98FF98",
            "Peach": "#FFDAB9",
            "Sky Blue": "#87CEEB",
            "Sea Green": "#2E8B57",
            "Crimson": "#DC143C",
            "Slate Gray": "#708090",
            "Khaki": "#F0E68C",
            "Orchid": "#DA70D6",
            "Periwinkle": "#CCCCFF",
            "Rose": "#FF007F",
            "Siena": "#A0522D",
            "Amber": "#FFBF00",
            "Azure": "#007FFF",
            "Emerald": "#50C878",
            "Ruby": "#E0115F",
            "Topaz": "#FFC87C",
            "Cobalt": "#0047AB",
            "Jade": "#00A86B",
            "Onyx": "#353839",
            "Pearl": "#EAE0C8"
        }

        selected_color = color_map.get(
            color_name,
            "#3B82F6"
        )

        chart_view = self.dashboard.chart_view
        ax = chart_view.ax

        # ----------------------------------------
        # Check whether a chart exists
        # ----------------------------------------

        if not ax.has_data():
            messagebox.showwarning(
                "No Chart",
                "Please generate a chart first."
            )
            return

        try:

            chart = controls.chart_dropdown.get()

            # ----------------------------------------
            # Bar / Column / Histogram
            # ----------------------------------------

            if chart in [
                "Bar Chart",
                "Column Chart",
                "Histogram"
            ]:

                for patch in ax.patches:
                    patch.set_facecolor(
                        selected_color
                    )

            # ----------------------------------------
            # Line Chart
            # ----------------------------------------

            elif chart == "Line Chart":

                for line in ax.lines:
                    line.set_color(
                        selected_color
                    )

                    line.set_markerfacecolor(
                        selected_color
                    )

                    line.set_markeredgecolor(
                        selected_color
                    )

            # ----------------------------------------
            # Scatter Plot
            # ----------------------------------------

            elif chart == "Scatter Plot":

                for collection in ax.collections:
                    collection.set_facecolor(
                        selected_color
                    )

                    collection.set_edgecolor(
                        selected_color
                    )

            # ----------------------------------------
            # Pie Chart
            # ----------------------------------------

            elif chart == "Pie Chart":

                palette = controls.palette_dropdown.get()

                palette_map = {

                    "Default": [
                        "#3B82F6",
                        "#22C55E",
                        "#F97316",
                        "#8B5CF6",
                        "#EF4444",
                        "#06B6D4",
                        "#EAB308",
                        "#EC4899"
                    ],

                    "Ocean": [
                        "#0EA5E9",
                        "#0284C7",
                        "#0369A1",
                        "#075985",
                        "#0891B2",
                        "#06B6D4",
                        "#14B8A6",
                        "#2DD4BF"
                    ],

                    "Nature": [
                        "#166534",
                        "#15803D",
                        "#16A34A",
                        "#22C55E",
                        "#65A30D",
                        "#84CC16",
                        "#059669",
                        "#10B981"
                    ],

                    "Warm": [
                        "#DC2626",
                        "#EA580C",
                        "#F97316",
                        "#F59E0B",
                        "#EAB308",
                        "#EF4444",
                        "#FB7185",
                        "#F43F5E"
                    ],

                    "Purple": [
                        "#581C87",
                        "#6B21A8",
                        "#7E22CE",
                        "#9333EA",
                        "#A855F7",
                        "#C084FC",
                        "#D8B4FE",
                        "#E9D5FF"
                    ],

                    "Monochrome": [
                        "#111827",
                        "#1F2937",
                        "#374151",
                        "#4B5563",
                        "#6B7280",
                        "#9CA3AF",
                        "#D1D5DB",
                        "#E5E7EB"
                    ],

                    "Divine": [
                        "#015234",
                        "#0C7C4C",
                        "#0AC376",
                        "#C7D6D3",
                        "#76C8AF",
                        "#5C736A",
                        "#00C9A7",
                        "#131A18"
                    ]
                }

                selected_palette = palette_map.get(
                    palette,
                    palette_map["Default"]
                )

                pie_patches = ax.patches

                for index, patch in enumerate(
                    pie_patches
                ):

                    if index < len(selected_palette):

                        patch.set_facecolor(
                            selected_palette[index]
                        )

            # ----------------------------------------
            # Refresh chart
            # ----------------------------------------

            chart_view.draw()


        except Exception as e:

            messagebox.showerror(
                "Color Error",
                str(e)
            )
    
    # ======================================================
    # Clean Dataset — Review Window
    # ======================================================

    def clean_data(self):
        if self.current_df is None:
            messagebox.showwarning(
                "No Dataset",
                "Please upload a dataset first."
            )
            return

        try:
            from ui.components.cleaning_review_window import (
                CleaningReviewWindow
            )

            self.cleaning_window = CleaningReviewWindow(
                master=self,
                dataframe=self.current_df,
                cleaner=self.cleaner,
                on_apply=self.apply_cleaning_changes
            )

        except Exception as e:
            messagebox.showerror(
                "Cleaning Window Error",
                f"Could not open the cleaning review window:\n{e}"
            )

    # ======================================================
    # Apply Approved Cleaning Changes
    # ======================================================

    def apply_cleaning_changes(self, cleaned_df):
        self.current_df = cleaned_df.copy(deep=True)

        if hasattr(self, "current_dataset_name"):
            self.datasets[self.current_dataset_name] = (
                self.current_df.copy(deep=True)
            )

        self.refresh_dashboard()

        # Refresh AI Chat if it is currently open.
        if hasattr(self, "ai_chat_window"):
            try:
                if self.ai_chat_window.winfo_exists():
                    self.ai_chat_window.refresh_dataset_context(
                        show_welcome=False
                    )
            except Exception:
                pass


    # ======================================================
    # Export Cleaned Dataset
    # ======================================================

    def export_cleaned_dataset(self):
        if self.current_df is None:
            messagebox.showwarning(
                "No Dataset",
                "There is no dataset to export."
            )
            return

        try:
            file_path = filedialog.asksaveasfilename(
                parent=self,
                title="Export Cleaned Dataset",
                defaultextension=".xlsx",
                filetypes=[
                    ("Excel Workbook", "*.xlsx"),
                    ("CSV File", "*.csv"),
                ],
                initialfile="cleaned_dataset.xlsx"
            )

            # User cancelled the save dialog.
            if not file_path:
                return

            if file_path.lower().endswith(".csv"):
                self.current_df.to_csv(
                    file_path,
                    index=False,
                    encoding="utf-8-sig"
                )

            elif file_path.lower().endswith(".xlsx"):
                self.current_df.to_excel(
                    file_path,
                    index=False,
                    engine="openpyxl"
                )

            else:
                messagebox.showwarning(
                    "Unsupported Format",
                    "Please save the dataset as CSV or Excel."
                )
                return

            messagebox.showinfo(
                "Export Successful",
                f"Your cleaned dataset has been saved to:\n\n"
                f"{file_path}"
            )

        except Exception as e:
            messagebox.showerror(
                "Export Error",
                f"Could not export the cleaned dataset:\n\n{e}"
            )
    # ======================================================
    # Dataset Statistics
    # ======================================================

    def show_statistics(self):

        if self.current_df is None:

            messagebox.showwarning(
                "No Dataset",
                "Please upload a dataset first."
            )

            return

        try:

            summary = self.statistics.dataset_summary(
                self.current_df
            )

            descriptive = self.current_df.describe(include="all")

            missing = self.statistics.missing_values(
                self.current_df
            )

            data_types = self.statistics.data_types(
                self.current_df
            )

            numeric_columns = self.statistics.numeric_columns(
                self.current_df
            )

            categorical_columns = self.statistics.categorical_columns(
                self.current_df
            )

            self.statistics_window = StatisticsPanel(
                self,
                summary,
                descriptive,
                missing,
                data_types,
                numeric_columns,
                categorical_columns
            )

           

        except Exception as e:

            messagebox.showerror(
                "Statistics Error",
                str(e)
            )
    # ======================================================
    # Merge Window
    # ======================================================

    def open_merge_panel(self):

        if len(self.datasets) < 2:

            messagebox.showwarning(
                "Merge Data",
                "Please load at least two datasets before merging."
            )

            return
        
        self.merge_window = MergePanel(self)

        self.merge_window.merge_button.configure(
            command=self.execute_merge
        )

        dataset_names = list(self.datasets.keys())

        self.merge_window.left_dataset.configure(
            values=dataset_names
        )

        self.merge_window.right_dataset.configure(
            values=dataset_names
        )

        self.merge_window.load_dataset_columns(
            self.datasets
        )

        self.merge_window.left_dataset.set(
            dataset_names[0]
        )

        self.merge_window.right_dataset.set(
            dataset_names[1]
        )

        self.merge_window.update_left_columns(
            dataset_names[0]
        )

        self.merge_window.update_right_columns(
            dataset_names[1]
        )

    def execute_merge(self):

        panel = self.merge_window

        left_name = panel.left_dataset.get()
        right_name = panel.right_dataset.get()

        left_key = panel.left_key.get()
        right_key = panel.right_key.get()

        join_type = panel.join_type.get()

        left_df = self.datasets[left_name]
        right_df = self.datasets[right_name]

        merged_df = self.merge_engine.merge(
            left_df,
            right_df,
            left_key,
            right_key,
            join_type
        )

        dataset_name = f"{left_name}_{right_name}_Merged"

        self.datasets[dataset_name] = merged_df

        self.current_df = merged_df

        self.current_dataset_name = dataset_name

        self.refresh_dashboard()
        
      

        panel.destroy()


    def refresh_dashboard(self):

        summary = self.analyzer.get_summary(
            self.current_df
        )
        # -----------------------------
        # Smart KPI cards
        # -----------------------------

        kpis = self.smart_kpi.generate(
            self.current_df
        )

        print("\n===== GENERATED KPIs =====")
        print(kpis)

        self.dashboard.smart_kpi_panel.update_cards(
            kpis
        )

        self.dashboard.rows_card.update_value(summary["rows"])

        self.dashboard.columns_card.update_value(summary["columns"])

        self.dashboard.missing_card.update_value(
            summary["missing_values"]
        )

        self.dashboard.memory_card.update_value(
            f"{summary['memory']} KB"
        )

        print("\n===== MERGED DATASET =====")
        print(self.current_df.head())
        print(self.current_df.shape)

        controls = self.dashboard.chart_controls

        columns = list(self.current_df.columns)

        controls.x_dropdown.configure(values=columns)
        controls.y_dropdown.configure(values=columns)

        if columns:

            controls.x_dropdown.set(columns[0])
            controls.y_dropdown.set(columns[0])

        

    # ======================================================
    # Correlation Analysis
    # ======================================================

    def show_correlation(self):

        if self.current_df is None:

            messagebox.showwarning(
                "No Dataset",
                "Please upload a dataset first."
            )

            return

        try:

            corr = self.statistics.correlation_matrix(
                self.current_df
            )

            if corr is None or corr.shape[1] < 2:

                messagebox.showwarning(
                    "Correlation",
                    "Dataset requires at least two numeric columns."
                )

                return

            CorrelationWindow(
                self,
                corr
            )

            
        except Exception as e:

            messagebox.showerror(
                "Correlation Error",
                str(e)
            )

    # ======================================================
    # Data Analysis
    # ======================================================

    def show_data_analysis(self):

        if self.current_df is None:
            messagebox.showwarning(
                "No Dataset",
                "Please upload a dataset first."
            )
            return

        try:

            self.analysis_window = DataAnalysisPanel(
                self
            )

           

        except Exception as e:

            messagebox.showerror(
                "Data Analysis Error",
                str(e)
            )

    def show_document_assistant(self):
        self.document_assistant_window = DocumentAssistantPanel(self)
       

    def show_ai_chat(self):
        self.ai_chat_window = AIChatPanel(self)

    
    # ======================================================
    # Settings Navigation
    # ======================================================

    def open_settings(self):
        """Display the Settings page."""

        # Hide the Dashboard.
        self.dashboard.pack_forget()

        # Create Settings only once.
        if not hasattr(self, "settings_page"):
            self.settings_page = SettingsPage(
                self,
                app=self
            )

        self.settings_page.pack(
            side="right",
            fill="both",
            expand=True
        )

    def show_dashboard(self):
        """Close Settings and return to the Dashboard."""

        # Hide Settings if it exists.
        if hasattr(self, "settings_page"):
            self.settings_page.pack_forget()

        # Restore the existing Dashboard.
        self.dashboard.pack(
            side="right",
            fill="both",
            expand=True
        )
        
    # ======================================================
    # Run Application
    # ======================================================

    def run(self):
        self.mainloop()