import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import pandas as pd
import customtkinter as ctk


class CleaningReviewWindow(ctk.CTkToplevel):
    """
    Staged data-cleaning review window.

    Changes are applied to a working copy. The application's dataset is only
    updated when the user clicks "Apply Changes".
    """

    def __init__(self, master, dataframe, cleaner, on_apply):
        super().__init__(master)
        self.master_app = master
        self.cleaner = cleaner
        self.on_apply = on_apply
        self.original_df = dataframe.copy(deep=True)
        self.working_df = dataframe.copy(deep=True)
        self.ignored = set()
        self.issues = []
        self.auto_clean_report = None
        self.fixed_issues = set()
        # Issue filtering
        self.search_var = tk.StringVar(value="")
        self.issue_type_var = tk.StringVar(value="All Issues")

        self.title("InsightAI — Review & Clean Data")
        self.geometry("1120x720")
        self.minsize(850, 560)
        self.transient(master)
        self.grab_set()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        heading = ctk.CTkLabel(
            self,
            text="Data Cleaning Review",
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        heading.grid(row=0, column=0, padx=20, pady=(18, 4), sticky="w")

        self.summary_label = ctk.CTkLabel(
            self, text="", anchor="w", justify="left"
        )
        self.summary_label.grid(
            row=1, column=0, padx=20, pady=(0, 12), sticky="ew"
        )

        table_frame = ctk.CTkFrame(self)
        table_frame.grid(
            row=2, column=0, padx=20, pady=4, sticky="nsew"
        )
        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(1, weight=1)

        columns = ("issue", "row", "column", "value", "details")
        # =========================
        # Issue Search and Filters
        # =========================

        filter_frame = ctk.CTkFrame(table_frame, fg_color="transparent")
        filter_frame.grid(row=0, column=0, sticky="ew", padx=5, pady=(5, 10))

        # Search field
        self.search_entry = ctk.CTkEntry(
            filter_frame,
            textvariable=self.search_var,
            placeholder_text="Search issue, column, value, or details...",
            width=320
        )
        self.search_entry.grid(row=0, column=0, padx=(0, 10), pady=5)

        # Issue type dropdown
        self.issue_type_menu = ctk.CTkOptionMenu(
            filter_frame,
            variable=self.issue_type_var,
            values=["All Issues"],
            command=lambda _value: self.refresh_issue_display()
        )
        self.issue_type_menu.grid(row=0, column=1, padx=(0, 10), pady=5)

        # Clear filters button
        self.clear_filters_btn = ctk.CTkButton(
            filter_frame,
            text="Clear Filters",
            width=110,
            command=self.clear_issue_filters
        )
        self.clear_filters_btn.grid(row=0, column=2, padx=5, pady=5)

        # Update results as the user types
        self.search_var.trace_add(
            "write",
            lambda *_args: self.refresh_issue_display()
        )
        self.tree = ttk.Treeview(
            table_frame, 
            columns=columns, 
            show="headings",
            selectmode="extended"

        )
        headings = {
            "issue": ("Issue", 170),
            "row": ("Row position", 95),
            "column": ("Column", 150),
            "value": ("Current value", 190),
            "details": ("Details", 390),
        }
        for key, (label, width) in headings.items():
            self.tree.heading(key, text=label)
            self.tree.column(key, width=width, minwidth=70, anchor="w")

        y_scroll = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.tree.yview
        )
        x_scroll = ttk.Scrollbar(
            table_frame, orient="horizontal", command=self.tree.xview
        )
        self.tree.configure(
            yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set
        )
        # Reserve row 0 for the search and filter controls.
        # Display the table and scrollbars in row 1.

        table_frame.grid_rowconfigure(0, weight=0)
        table_frame.grid_rowconfigure(1, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_columnconfigure(1, weight=0)

        # =========================
        # Issue Search and Filters
        # =========================

        filter_frame = ctk.CTkFrame(
            table_frame,
            fg_color="transparent"
        )

        filter_frame.grid(
            row=0,
            column=0,
            columnspan=2,
            padx=5,
            pady=8,
            sticky="ew"
        )

        filter_frame.grid_columnconfigure(0, weight=1)

        self.search_var = tk.StringVar(value="")

        self.search_entry = ctk.CTkEntry(
            filter_frame,
            textvariable=self.search_var,
            placeholder_text="Search issues, columns, values, or details..."
        )

        self.search_entry.grid(
            row=0,
            column=0,
            padx=(0, 10),
            pady=5,
            sticky="ew"
        )

        self.issue_type_var = tk.StringVar(value="All Issues")

        self.issue_type_menu = ctk.CTkOptionMenu(
            filter_frame,
            variable=self.issue_type_var,
            values=["All Issues"],
            command=lambda _value: self.refresh_issue_display()
        )

        self.issue_type_menu.grid(
            row=0,
            column=1,
            padx=(0, 10),
            pady=5
        )

        self.clear_filters_btn = ctk.CTkButton(
            filter_frame,
            text="Clear Filters",
            command=self.clear_issue_filters,
            width=110
        )

        self.clear_filters_btn.grid(
            row=0,
            column=2,
            padx=5,
            pady=5
        )

        self.search_var.trace_add(
            "write",
            lambda *_args: self.refresh_issue_display()
        )

        self.tree.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        y_scroll.grid(
            row=1,
            column=1,
            sticky="ns"
        )

        x_scroll.grid(
            row=2,
            column=0,
            sticky="ew"
        )
        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.grid(
            row=3, column=0, padx=20, pady=(12, 6), sticky="ew"
        )
        for col in range(5):
            action_frame.grid_columnconfigure(col, weight=1)
        
        action_frame.grid_rowconfigure(1, weight=0)

        ctk.CTkButton(
            action_frame, text="Fix Value", command=self.fix_selected_value
        ).grid(row=0, column=0, padx=4, pady=4, sticky="ew")
        ctk.CTkButton(
            action_frame,
            text="Replace with Missing",
            command=self.replace_selected_with_missing,
        ).grid(row=0, column=1, padx=4, pady=4, sticky="ew")
        ctk.CTkButton(
            action_frame, text="Remove Row", command=self.remove_selected_row,
            fg_color="#B91C1C", hover_color="#991B1B"
        ).grid(row=0, column=2, padx=4, pady=4, sticky="ew")
        ctk.CTkButton(
            action_frame, text="Ignore Issue", command=self.ignore_selected
        ).grid(row=0, column=3, padx=4, pady=4, sticky="ew")

        ctk.CTkButton(
            action_frame,
            text="Find & Replace",
            command=self.open_find_replace
        ).grid(row=0, column=4, padx=4, pady=4, sticky="ew")

        ctk.CTkButton(
            action_frame,
            text="Remove Negative Signs",
            command=self.open_remove_negative_signs,
            fg_color="#B45309",
            hover_color="#92400E"
        ).grid(row=1, column=0, columnspan=5, padx=4, pady=4, sticky="ew")

        ctk.CTkButton(
            action_frame,
            text="Remove Duplicate Rows",
            command=self.open_remove_all_duplicates,
            fg_color="#7C3AED",
            hover_color="#6D28D9"
        ).grid(
            row=2,
            column=0,
            columnspan=5,
            padx=4,
            pady=4,
            sticky="ew"
        )

        ctk.CTkButton(
            action_frame,
            text="Remove Duplicates in Column",
            command=self.open_remove_duplicates_in_column,
            fg_color="#2563EB",
            hover_color="#1D4ED8"
        ).grid(
            row=3,
            column=0,
            columnspan=5,
            padx=4,
            pady=4,
            sticky="ew"
        )

        ctk.CTkButton(
            action_frame,
            text="Handle Missing Values",
            command=self.open_handle_missing_values,
            fg_color="#0F766E",
            hover_color="#115E59"
        ).grid(
            row=4,
            column=0,
            columnspan=5,
            padx=4,
            pady=4,
            sticky="ew"
        )
        bottom = ctk.CTkFrame(self, fg_color="transparent")
        bottom.grid(row=4, column=0, padx=20, pady=(4, 18), sticky="ew")
        bottom.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            bottom, text="Changes are staged until you apply them.", anchor="w"
        )
        self.status_label.grid(row=0, column=0, sticky="w", padx=(0, 8))

        # ------------------------------------------------------
        # Bottom Action Bar
        # ------------------------------------------------------

        bottom = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        bottom.grid(
            row=4,
            column=0,
            padx=20,
            pady=(4, 18),
            sticky="ew"
        )

        bottom.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            bottom,
            text="Changes are staged until you apply them.",
            anchor="w"
        )
        self.status_label.grid(
            row=0,
            column=0,
            sticky="w",
            padx=(0, 8)
        )

        # Safe Auto Clean
        ctk.CTkButton(
            bottom,
            text="Safe Auto Clean (Preview)",
            command=self.preview_auto_clean,
            width=190
        ).grid(
            row=0,
            column=1,
            padx=4
        )

        # Export Cleaned Dataset
        ctk.CTkButton(
            bottom,
            text="Export Cleaned Dataset",
            command=self.export_cleaned_dataset,
            width=180,
            fg_color="#0369A1",
            hover_color="#075985"
        ).grid(
            row=0,
            column=2,
            padx=4
        )

        # Apply Changes
        ctk.CTkButton(
            bottom,
            text="Apply Changes",
            command=self.apply_changes,
            width=150,
            fg_color="#15803D",
            hover_color="#166534"
        ).grid(
            row=0,
            column=3,
            padx=4
        )

        # Cancel
        ctk.CTkButton(
            bottom,
            text="Cancel",
            command=self.destroy,
            width=90,
            fg_color="gray",
            hover_color="#555555"
        ).grid(
            row=0,
            column=4,
            padx=(4, 0)
        )

        self.refresh_issues()

    @staticmethod
    def _display_value(value, limit=100):
        try:
            if pd.isna(value):
                text = "<missing>"
            else:
                text = str(value)
        except (TypeError, ValueError):
            text = str(value)
        return text if len(text) <= limit else text[: limit - 3] + "..."

    def _issue_key(self, issue):
        return (
            issue["kind"], issue.get("row"), str(issue.get("column")),
            self._display_value(issue.get("value"))
        )

    def _collect_issues(self):
        df = self.working_df
        issues = []

        if df is None or df.empty:
            return issues

        # --------------------------------------------------
        # 1. Detect actual missing cells using pandas
        # --------------------------------------------------
        missing_mask = df.isna()

        for column in df.columns:
            missing_positions = missing_mask[column].to_numpy().nonzero()[0]

            for pos in missing_positions:
                issues.append({
                    "kind": "Missing value",
                    "row": int(pos),
                    "column": column,
                    "value": None,
                    "details": "Cell is empty or null."
                })

        # --------------------------------------------------
        # 2. Detect possible missing-value text markers
        # --------------------------------------------------
        markers = {
            "", "na", "n/a", "nan", "null", "none", "-",
            "?", "unknown", "not available", "not applicable"
        }

        text_columns = df.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:
            series = df[column]

            marker_mask = (
                series.astype("string")
                .str.strip()
                .str.lower()
                .isin(markers)
                & series.notna()
            )

            for pos in marker_mask.to_numpy().nonzero()[0]:
                issues.append({
                    "kind": "Missing marker",
                    "row": int(pos),
                    "column": column,
                    "value": series.iloc[pos],
                    "details": "Text marker may represent missing data."
                })

        # --------------------------------------------------
        # 3. Detect leading/trailing whitespace
        # --------------------------------------------------
        for column in text_columns:
            series = df[column]

            whitespace_mask = (
                series.map(
                    lambda value: (
                        isinstance(value, str)
                        and value != value.strip()
                    )
                )
            )

            for pos in whitespace_mask.to_numpy().nonzero()[0]:
                issues.append({
                    "kind": "Whitespace",
                    "row": int(pos),
                    "column": column,
                    "value": series.iloc[pos],
                    "details": "Leading or trailing spaces detected."
                })

        # --------------------------------------------------
        # 4. Detect potentially invalid values
        # --------------------------------------------------
        import time

        invalid_start = time.perf_counter()

        try:
            invalid = self.cleaner.review_invalid_values(df)

            for column, found in invalid.items():
                for item in found:
                    pos = int(item["row_index"])

                    issues.append({
                        "kind": "Potentially invalid value",
                        "row": pos,
                        "column": column,
                        "value": item["original_value"],
                        "details": " ".join(item["reasons"])
                    })

        except Exception as exc:
            print(f"Invalid-value detector error: {exc}")

        print(
            "Invalid-value detection: "
            f"{time.perf_counter() - invalid_start:.2f} seconds"
        )

        # --------------------------------------------------
        # 5. Detect exact duplicate rows
        # --------------------------------------------------
        duplicate_mask = df.duplicated(keep="first")

        for pos in duplicate_mask.to_numpy().nonzero()[0]:
            issues.append({
                "kind": "Exact duplicate row",
                "row": int(pos),
                "column": "—",
                "value": "Entire row",
                "details": (
                    "Matches an earlier row; confirm before removal."
                )
            })

        # --------------------------------------------------
        # 6. Detect empty and constant columns
        # --------------------------------------------------
        import time

        inspect_start = time.perf_counter()

        try:
            report = self.cleaner.inspect_dataset(df)

            summary_items = [
                (
                    "Empty columns",
                    report.get("empty_columns", []),
                    "Column has no non-missing values."
                ),
                (
                    "Constant columns",
                    report.get("constant_columns", []),
                    "Column has one or fewer distinct non-missing values."
                ),
            ]

            for kind, values, details in summary_items:
                for column in values:
                    issues.append({
                        "kind": kind,
                        "row": None,
                        "column": column,
                        "value": "—",
                        "details": details
                    })

        except Exception as exc:
            print(f"Dataset inspection error: {exc}")

        print(
            "Dataset inspection: "
            f"{time.perf_counter() - inspect_start:.2f} seconds"
        )

        # --------------------------------------------------
        # 7. Remove duplicate issue records
        # --------------------------------------------------
        unique = []
        seen = set()

        for issue in issues:
            key = self._issue_key(issue)

            if key not in seen:
                seen.add(key)
                unique.append(issue)

        return unique


    def clear_issue_filters(self):
        """Clear the search and restore all issue types."""
        self.search_var.set("")
        self.issue_type_var.set("All Issues")
        self.refresh_issue_display()


    def refresh_issue_display(self):
        """Display issues matching the active filters."""

        # Update the available issue types.
        issue_types = sorted({
            issue.get("kind", "Unknown")
            for issue in self.issues
        })

        options = ["All Issues"] + issue_types

        if list(self.issue_type_menu.cget("values")) != options:
            self.issue_type_menu.configure(values=options)

        selected_type = self.issue_type_var.get()
        search_text = self.search_var.get().strip().casefold()

        # Clear the current display without rerunning issue detection.
        for item in self.tree.get_children():
            self.tree.delete(item)

        visible = 0

        for index, issue in enumerate(self.issues):

            # Hide issues ignored during this session.
            key = self._issue_key(issue)

            if key in self.ignored:
                continue

            # Filter by issue type.
            if (
                selected_type != "All Issues"
                and issue.get("kind") != selected_type
            ):
                continue

            row = (
                "—"
                if issue.get("row") is None
                else str(issue["row"] + 1)
            )

            values = (
                issue.get("kind", "Unknown"),
                row,
                str(issue.get("column", "—")),
                self._display_value(issue.get("value")),
                issue.get("details", ""),
            )

            # Search across all displayed fields.
            if search_text:
                searchable_text = " ".join(
                    str(value) for value in values
                ).casefold()

                if search_text not in searchable_text:
                    continue

            self.tree.insert(
                "",
                "end",
                iid=str(index),
                values=values
            )

            visible += 1

        summary = self.get_cleaning_summary()

        self.summary_label.configure(
            text=(
                f"Working Dataset: {len(self.working_df):,} rows × "
                f"{len(self.working_df.columns):,} columns\n"
                f"Total Issues: {summary['total']:,}   |   "
                f"Visible Issues: {visible:,}   |   "
                f"Ignored Issues: {summary['ignored']:,}   |   "
                f"Unresolved Issues: {summary['unresolved']:,}"
            )
        )

    def get_cleaning_summary(self):
        """Calculate issue counts for the cleaning summary."""

        total_issues = len(self.issues)

        ignored_issues = sum(
            1
            for issue in self.issues
            if self._issue_key(issue) in self.ignored
        )

        fixed_issues = len(self.fixed_issues)

        unresolved_issues = sum(
            1
            for issue in self.issues
            if self._issue_key(issue) not in self.ignored
        )

        return {
            "total": total_issues,
            "ignored": ignored_issues,
            "fixed": fixed_issues,
            "unresolved": unresolved_issues,
        }
    
    def refresh_issues(self):
        import time

        total_start = time.perf_counter()

        # Clear the existing issue list.
        for item in self.tree.get_children():
            self.tree.delete(item)

        clear_time = time.perf_counter()

        # Detect issues.
        self.issues = self._collect_issues()

        collect_time = time.perf_counter()

        # Display issues using the active search and filters.
        self.refresh_issue_display()

        display_time = time.perf_counter()

        # Performance measurements.
        total_time = time.perf_counter() - total_start

        print("\n--- InsightAI Cleaning Performance ---")
        print(f"Clear old issues: {clear_time - total_start:.2f} seconds")
        print(f"Detect issues:    {collect_time - clear_time:.2f} seconds")
        print(f"Display issues:   {display_time - collect_time:.2f} seconds")
        print(f"Total time:       {total_time:.2f} seconds")
        print(f"Dataset rows:     {len(self.working_df):,}")
        print(f"Dataset columns:  {len(self.working_df.columns):,}")
        print(f"Issues detected:  {len(self.issues):,}")

    def _selected_issue(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning(
                "Select an Issue", "Select an issue from the list first.",
                parent=self
            )
            return None
        return self.issues[int(selected[0])]

    def _actionable_cell(self, issue):
        row = issue.get("row")
        column = issue.get("column")
        if row is None or column not in self.working_df.columns:
            messagebox.showinfo(
                "Column-Level Finding",
                "This is a column-level finding, not a single cell. "
                "Review it and decide separately whether the column is needed.",
                parent=self
            )
            return None
        if not 0 <= row < len(self.working_df):
            messagebox.showwarning(
                "Issue Changed", "This row is no longer available. Refreshing.",
                parent=self
            )
            self.refresh_issues()
            return None
        return row, column

    def fix_selected_value(self):
        issue = self._selected_issue()
        if issue is None:
            return
        target = self._actionable_cell(issue)
        if target is None:
            return
        row, column = target
        old_value = self.working_df.iloc[row][column]
        new_value = simpledialog.askstring(
            "Fix Value",
            f"Enter the corrected value for column '{column}', row {row + 1}:\n"
            f"Current value: {self._display_value(old_value)}",
            initialvalue="" if pd.isna(old_value) else str(old_value),
            parent=self,
        )
        if new_value is None:
            return
        try:
            # Capture the selected issue before changing the dataset.
            issue_key = self._issue_key(issue)

            # Apply the correction.
            self.working_df = self.cleaner.fix_cell_value(
                self.working_df, row, column, new_value
            )

            # Re-detect issues in the updated dataset.
            self.issues = self._collect_issues()

            # Check whether the selected issue still exists.
            remaining_keys = {
                self._issue_key(found_issue)
                for found_issue in self.issues
            }

            if issue_key not in remaining_keys:
                self.fixed_issues.add(issue_key)

            self.status_label.configure(
                text=f"Staged correction for '{column}', row {row + 1}."
            )

            self.refresh_issue_display()

        except Exception as exc:
            messagebox.showerror(
                "Could Not Fix Value",
                str(exc),
                parent=self
            )
            self.refresh_issues()

    def open_find_replace(self):
        """Open the Find and Replace dialog."""
        import customtkinter as ctk
        from tkinter import messagebox

        if self.working_df is None or self.working_df.empty:
            messagebox.showwarning(
                "No Dataset",
                "Load a dataset before using Find & Replace.",
                parent=self
            )
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("Find & Replace")
        dialog.geometry("520x420")
        dialog.transient(self)
        dialog.grab_set()

        dialog.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            dialog,
            text="Find & Replace",
            font=ctk.CTkFont(size=20, weight="bold")
        ).grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        ctk.CTkLabel(
            dialog,
            text="Choose where to search:"
        ).grid(row=1, column=0, padx=20, pady=(8, 4), sticky="w")

        columns = ["All columns"] + [
            str(column) for column in self.working_df.columns
        ]

        column_var = ctk.StringVar(value="All columns")

        column_menu = ctk.CTkOptionMenu(
            dialog,
            variable=column_var,
            values=columns
        )
        column_menu.grid(
            row=2, column=0, padx=20, pady=5, sticky="ew"
        )

        ctk.CTkLabel(
            dialog,
            text="Find:"
        ).grid(row=3, column=0, padx=20, pady=(10, 4), sticky="w")

        find_entry = ctk.CTkEntry(
            dialog,
            placeholder_text="Enter the value or text to find"
        )
        find_entry.grid(
            row=4, column=0, padx=20, pady=5, sticky="ew"
        )

        ctk.CTkLabel(
            dialog,
            text="Replace with:"
        ).grid(row=5, column=0, padx=20, pady=(10, 4), sticky="w")

        replace_entry = ctk.CTkEntry(
            dialog,
            placeholder_text="Enter the replacement value"
        )
        replace_entry.grid(
            row=6, column=0, padx=20, pady=5, sticky="ew"
        )

        preview_label = ctk.CTkLabel(
            dialog,
            text="Preview: enter a value and select Preview Changes.",
            wraplength=470,
            justify="left"
        )
        preview_label.grid(
            row=7, column=0, padx=20, pady=12, sticky="w"
        )

        def find_matches():
            search_text = find_entry.get()

            if search_text == "":
                messagebox.showwarning(
                    "Find Value",
                    "Enter a value to find.",
                    parent=dialog
                )
                return None

            selected_column = column_var.get()

            if selected_column == "All columns":
                search_columns = list(self.working_df.columns)
            else:
                search_columns = [
                    column
                    for column in self.working_df.columns
                    if str(column) == selected_column
                ]

            matches = []

            for column in search_columns:
                values = self.working_df[column]

                mask = (
                    values.astype("string")
                    .str.contains(
                        search_text,
                        case=False,
                        regex=False,
                        na=False
                    )
                )

                for row_position in values.index[mask]:
                    matches.append((row_position, column))

            return matches

        def preview_changes():
            matches = find_matches()

            if matches is None:
                return

            preview_label.configure(
                text=(
                    f"Preview: {len(matches):,} matching cells found.\n"
                    "Review the count before applying the replacement."
                )
            )

    
        def apply_replacement():
            matches = find_matches()

            if matches is None:
                return

            if not matches:
                messagebox.showinfo(
                    "No Matches",
                    "No matching cells were found.",
                    parent=dialog
                )
                return

            search_text = find_entry.get()
            replacement_text = replace_entry.get()

            confirmed = messagebox.askyesno(
                "Confirm Replacement",
                f"Replace matching text in {len(matches):,} cells?\n\n"
                "Numeric columns will remain numeric when the replacement "
                "produces valid numeric values.",
                parent=dialog
            )

            if not confirmed:
                return

            try:
                import pandas as pd
                from pandas.api.types import (
                    is_bool_dtype,
                    is_datetime64_any_dtype,
                    is_float_dtype,
                    is_integer_dtype,
                )

                updated_df = self.working_df.copy(deep=True)
                changed_count = 0

                for row_position, column in matches:
                    old_value = updated_df.at[row_position, column]

                    if pd.isna(old_value):
                        continue

                    old_text = str(old_value)

                    # Replace the matching text, ignoring case.
                    start = old_text.casefold().find(
                        search_text.casefold()
                    )

                    if start == -1:
                        continue

                    new_text = (
                        old_text[:start]
                        + replacement_text
                        + old_text[start + len(search_text):]
                    )

                    dtype = updated_df[column].dtype

                    # Preserve numeric column types.
                    if is_bool_dtype(dtype) or is_datetime64_any_dtype(dtype):
                        raise ValueError(
                            f"Text replacement is not supported for "
                            f"boolean or datetime column '{column}'."
                        )

                    if is_integer_dtype(dtype):
                        converted_value = pd.to_numeric(
                            new_text,
                            errors="raise"
                        )

                        if pd.isna(converted_value) or not float(
                            converted_value
                        ).is_integer():
                            raise ValueError(
                                f"Replacement '{new_text}' is not a "
                                f"whole number for column '{column}'."
                            )

                        converted_value = int(converted_value)

                    elif is_float_dtype(dtype):
                        converted_value = pd.to_numeric(
                            new_text,
                            errors="raise"
                        )

                    else:
                        converted_value = new_text

                    updated_df.at[row_position, column] = converted_value
                    changed_count += 1

                self.working_df = updated_df
                self.issues = self._collect_issues()
                self.refresh_issue_display()

                self.status_label.configure(
                    text=f"Find & Replace updated {changed_count:,} cells."
                )

                messagebox.showinfo(
                    "Replacement Complete",
                    f"Updated {changed_count:,} cells.",
                    parent=dialog
                )

                dialog.destroy()

            except Exception as exc:
                messagebox.showerror(
                    "Replacement Failed",
                    str(exc),
                    parent=dialog
                )
    
        button_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        button_frame.grid(
            row=8, column=0, padx=20, pady=(5, 20), sticky="ew"
        )
        button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkButton(
            button_frame,
            text="Preview Changes",
            command=preview_changes
        ).grid(row=0, column=0, padx=4, pady=4, sticky="ew")

        ctk.CTkButton(
            button_frame,
            text="Replace All",
            command=apply_replacement
        ).grid(row=0, column=1, padx=4, pady=4, sticky="ew")

        ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=dialog.destroy,
            fg_color="gray"
        ).grid(row=0, column=2, padx=4, pady=4, sticky="ew")


    def open_remove_negative_signs(self):
        """Preview and remove negative signs from a selected numeric column."""
        import customtkinter as ctk
        from tkinter import messagebox
        from pandas.api.types import is_numeric_dtype

        if self.working_df is None or self.working_df.empty:
            messagebox.showwarning(
                "No Dataset",
                "Load a dataset before removing negative signs.",
                parent=self
            )
            return

        numeric_columns = [
            str(column)
            for column in self.working_df.columns
            if is_numeric_dtype(self.working_df[column].dtype)
        ]

        if not numeric_columns:
            messagebox.showinfo(
                "No Numeric Columns",
                "The dataset contains no numeric columns.",
                parent=self
            )
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("Remove Negative Signs")
        dialog.geometry("520x340")
        dialog.transient(self)
        dialog.grab_set()
        dialog.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            dialog,
            text="Remove Negative Signs",
            font=ctk.CTkFont(size=20, weight="bold")
        ).grid(
            row=0, column=0, padx=20, pady=(20, 10), sticky="w"
        )

        ctk.CTkLabel(
            dialog,
            text=(
                "Choose a numeric column. Negative values will become "
                "positive; positive values and zeros will remain unchanged."
            ),
            wraplength=470,
            justify="left"
        ).grid(
            row=1, column=0, padx=20, pady=5, sticky="w"
        )

        column_var = ctk.StringVar(value=numeric_columns[0])

        ctk.CTkOptionMenu(
            dialog,
            variable=column_var,
            values=numeric_columns,
            command=lambda _value: preview_changes()
        ).grid(
            row=2, column=0, padx=20, pady=10, sticky="ew"
        )

        preview_label = ctk.CTkLabel(
            dialog,
            text="Select Preview to count negative values.",
            wraplength=470,
            justify="left"
        )
        preview_label.grid(
            row=3, column=0, padx=20, pady=10, sticky="w"
        )

        def preview_changes():
            column = column_var.get()
            negative_count = int(
                (self.working_df[column] < 0).sum()
            )

            examples = (
                self.working_df.loc[
                    self.working_df[column] < 0, column
                ].head(5).tolist()
            )

            preview_label.configure(
                text=(
                    f"Column: {column}\n"
                    f"Negative values to change: {negative_count:,}\n"
                    f"Example values: {examples}"
                )
            )

        def apply_changes():
            column = column_var.get()

            negative_count = int(
                (self.working_df[column] < 0).sum()
            )

            if negative_count == 0:
                messagebox.showinfo(
                    "Nothing to Change",
                    f"No negative values were found in '{column}'.",
                    parent=dialog
                )
                return

            confirmed = messagebox.askyesno(
                "Confirm Changes",
                f"Convert {negative_count:,} negative values in "
                f"'{column}' to positive values?\n\n"
                "Only proceed if these negative signs are data-entry "
                "errors. Legitimate negative values will also change.",
                parent=dialog
            )

            if not confirmed:
                return

            try:
                updated_df, changed_count = (
                    self.cleaner.remove_negative_signs(
                        self.working_df,
                        column
                    )
                )

                self.working_df = updated_df
                self.issues = self._collect_issues()
                print(
                    "Negative Billing Amount values remaining:",
                    int((self.working_df["Billing Amount"] < 0).sum())
                )

                self.status_label.configure(
                    text=(
                        f"Removed negative signs from "
                        f"{changed_count:,} values in '{column}'."
                    )
                )

                self.refresh_issue_display()

                messagebox.showinfo(
                    "Changes Staged",
                    f"Updated {changed_count:,} values in '{column}'.\n\n"
                    "The changes are staged. Use Apply Changes to commit "
                    "them to the main dataset.",
                    parent=dialog
                )

                dialog.destroy()

            except Exception as exc:
                messagebox.showerror(
                    "Could Not Update Values",
                    str(exc),
                    parent=dialog
                )

        button_frame = ctk.CTkFrame(
            dialog,
            fg_color="transparent"
        )
        button_frame.grid(
            row=4, column=0, padx=20, pady=(10, 20), sticky="ew"
        )

        button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkButton(
            button_frame,
            text="Preview",
            command=preview_changes
        ).grid(
            row=0, column=0, padx=4, pady=4, sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="Apply to Working Dataset",
            command=apply_changes
        ).grid(
            row=0, column=1, padx=4, pady=4, sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=dialog.destroy,
            fg_color="gray"
        ).grid(
            row=0, column=2, padx=4, pady=4, sticky="ew"
        )

    def replace_selected_with_missing(self):
        issue = self._selected_issue()
        if issue is None:
            return
        target = self._actionable_cell(issue)
        if target is None:
            return
        row, column = target
        if not messagebox.askyesno(
            "Replace with Missing",
            f"Replace the value in '{column}', row {row + 1} with a missing value?",
            parent=self,
        ):
            return
        try:
            self.working_df = self.cleaner.replace_cell_with_missing(
                self.working_df, row, column
            )
            self.status_label.configure(
                text=f"Staged missing value for '{column}', row {row + 1}."
            )
            self.refresh_issues()
        except Exception as exc:
            messagebox.showerror("Action Failed", str(exc), parent=self)

    def remove_selected_row(self):
        selected_items = self.tree.selection()

        if not selected_items:
            messagebox.showwarning(
                "No Issues Selected",
                "Please select one or more issues associated with rows.",
                parent=self
            )
            return

        # Collect unique row positions from selected issues.
        rows_to_remove = set()
        issues_without_rows = 0

        for item_id in selected_items:
            try:
                issue_index = int(item_id)
                issue = self.issues[issue_index]

                row = issue.get("row")

                if row is None:
                    issues_without_rows += 1
                    continue

                rows_to_remove.add(row)

            except (ValueError, IndexError):
                continue

        if not rows_to_remove:
            messagebox.showinfo(
                "Cannot Remove Rows",
                "None of the selected issues is associated with a specific row.",
                parent=self
            )
            return

        # Sort rows for a clear confirmation message.
        sorted_rows = sorted(rows_to_remove)
        row_numbers = ", ".join(str(row + 1) for row in sorted_rows)

        if not messagebox.askyesno(
            "Remove Selected Rows",
            f"Remove {len(sorted_rows)} unique row(s)?\n\n"
            f"Row numbers: {row_numbers}\n\n"
            "These changes will remain staged until you click Apply Changes.",
            parent=self
        ):
            return

        try:
            self.working_df, report = self.cleaner.remove_selected_rows(
                self.working_df,
                sorted_rows
            )

            self.status_label.configure(
                text=(
                    f"Staged removal of {len(sorted_rows)} row(s). "
                    f"Working rows: {len(self.working_df):,}."
                )
            )

            self.refresh_issues()

            if issues_without_rows:
                messagebox.showinfo(
                    "Some Issues Skipped",
                    f"{issues_without_rows} selected issue(s) were not tied "
                    "to a specific row and were not removed.",
                    parent=self
                )

        except Exception as exc:
            messagebox.showerror(
                "Could Not Remove Rows",
                str(exc),
                parent=self
            )


    def remove_all_duplicate_rows(self):
        """Preview and remove all exact duplicate rows."""

        from tkinter import messagebox

        if self.working_df is None or self.working_df.empty:
            messagebox.showwarning(
                "No Dataset",
                "Load a dataset before removing duplicates.",
                parent=self
            )
            return

        try:
            # Identify duplicate rows, keeping the first occurrence.
            duplicate_mask = self.working_df.duplicated(keep="first")
            duplicate_count = int(duplicate_mask.sum())

            if duplicate_count == 0:
                messagebox.showinfo(
                    "No Duplicates",
                    "No exact duplicate rows were found.",
                    parent=self
                )
                return

            confirmed = messagebox.askyesno(
                "Remove All Duplicate Rows",
                f"Found {duplicate_count:,} exact duplicate row(s).\n\n"
                "The first occurrence of each row will be kept. "
                "Subsequent identical rows will be removed.\n\n"
                "Changes will remain staged until you click Apply Changes.\n\n"
                "Do you want to continue?",
                parent=self
            )

            if not confirmed:
                return

            # Keep the first occurrence of each exact row.
            self.working_df = (
                self.working_df
                .drop_duplicates(keep="first")
                .copy()
            )

            self.status_label.configure(
                text=(
                    f"Staged removal of {duplicate_count:,} duplicate row(s). "
                    f"Working rows: {len(self.working_df):,}."
                )
            )

            # Refresh the detected issues.
            self.refresh_issues()

            messagebox.showinfo(
                "Duplicates Removed",
                f"Removed {duplicate_count:,} duplicate row(s) "
                "from the staged dataset.",
                parent=self
            )

        except Exception as exc:
            messagebox.showerror(
                "Could Not Remove Duplicates",
                str(exc),
                parent=self
            )

    def open_remove_all_duplicates(self):
        """Open a dialog to preview and remove exact duplicate rows."""

        import customtkinter as ctk
        from tkinter import messagebox

        if self.working_df is None or self.working_df.empty:
            messagebox.showwarning(
                "No Dataset",
                "Load a dataset before removing duplicates.",
                parent=self
            )
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("Remove Duplicate Rows")
        dialog.geometry("520x300")
        dialog.transient(self)
        dialog.grab_set()
        dialog.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            dialog,
            text="Remove Duplicate Rows",
            font=ctk.CTkFont(size=20, weight="bold")
        ).grid(
            row=0, column=0, padx=20, pady=(20, 10), sticky="w"
        )

        preview_label = ctk.CTkLabel(
            dialog,
            text="Click Preview to count exact duplicate rows.",
            wraplength=470,
            justify="left"
        )
        preview_label.grid(
            row=1, column=0, padx=20, pady=15, sticky="w"
        )

        def preview_duplicates():
            duplicate_count = int(
                self.working_df.duplicated(keep="first").sum()
            )

            preview_label.configure(
                text=(
                    f"Total rows: {len(self.working_df):,}\n"
                    f"Duplicate rows to remove: {duplicate_count:,}\n\n"
                    "The first occurrence of each identical row will be kept."
                )
            )

        def apply_duplicates():
            duplicate_count = int(
                self.working_df.duplicated(keep="first").sum()
            )

            if duplicate_count == 0:
                messagebox.showinfo(
                    "No Duplicates",
                    "No exact duplicate rows were found.",
                    parent=dialog
                )
                return

            confirmed = messagebox.askyesno(
                "Confirm Duplicate Removal",
                f"Remove {duplicate_count:,} exact duplicate row(s)?\n\n"
                "The first occurrence of each row will be kept.\n"
                "Changes will remain staged until you click Apply Changes.",
                parent=dialog
            )

            if not confirmed:
                return

            try:
                self.working_df = (
                    self.working_df
                    .drop_duplicates(keep="first")
                    .copy()
                )

                self.issues = self._collect_issues()

                self.status_label.configure(
                    text=(
                        f"Staged removal of {duplicate_count:,} duplicate rows. "
                        f"Working rows: {len(self.working_df):,}."
                    )
                )

                self.refresh_issue_display()

                messagebox.showinfo(
                    "Duplicates Removed",
                    f"Staged removal of {duplicate_count:,} duplicate row(s).\n\n"
                    "Click Apply Changes in the main window to commit the changes.",
                    parent=dialog
                )

                dialog.destroy()

            except Exception as exc:
                messagebox.showerror(
                    "Removal Failed",
                    str(exc),
                    parent=dialog
                )

        button_frame = ctk.CTkFrame(
            dialog,
            fg_color="transparent"
        )
        button_frame.grid(
            row=2, column=0, padx=20, pady=(10, 20), sticky="ew"
        )
        button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkButton(
            button_frame,
            text="Preview",
            command=preview_duplicates
        ).grid(
            row=0, column=0, padx=4, pady=4, sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="Remove Duplicates",
            command=apply_duplicates,
            fg_color="#7C3AED",
            hover_color="#6D28D9"
        ).grid(
            row=0, column=1, padx=4, pady=4, sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=dialog.destroy,
            fg_color="gray"
        ).grid(
            row=0, column=2, padx=4, pady=4, sticky="ew"
        )

    def open_remove_duplicates_in_column(self):
        """Remove duplicate values from a selected column, keeping the first row."""

        import customtkinter as ctk
        from tkinter import messagebox

        if self.working_df is None or self.working_df.empty:
            messagebox.showwarning(
                "No Dataset",
                "Load a dataset before removing duplicate values.",
                parent=self
            )
            return

        columns = [str(column) for column in self.working_df.columns]

        dialog = ctk.CTkToplevel(self)
        dialog.title("Remove Duplicate Values in Column")
        dialog.geometry("560x360")
        dialog.transient(self)
        dialog.grab_set()
        dialog.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            dialog,
            text="Remove Duplicate Values in Column",
            font=ctk.CTkFont(size=20, weight="bold")
        ).grid(
            row=0, column=0, padx=20, pady=(20, 10), sticky="w"
        )

        ctk.CTkLabel(
            dialog,
            text=(
                "Choose a column. Rows with repeated values in that column "
                "will be removed, keeping the first occurrence. Other columns "
                "in the removed rows will also be lost."
            ),
            wraplength=510,
            justify="left"
        ).grid(
            row=1, column=0, padx=20, pady=5, sticky="w"
        )

        column_var = ctk.StringVar(value=columns[0])

        ctk.CTkOptionMenu(
            dialog,
            variable=column_var,
            values=columns
        ).grid(
            row=2, column=0, padx=20, pady=10, sticky="ew"
        )

        preview_label = ctk.CTkLabel(
            dialog,
            text="Click Preview to count repeated values.",
            wraplength=510,
            justify="left"
        )
        preview_label.grid(
            row=3, column=0, padx=20, pady=10, sticky="w"
        )

        def get_duplicate_mask():
            column = column_var.get()
            return self.working_df[column].duplicated(keep="first")

        def preview_duplicates():
            try:
                mask = get_duplicate_mask()
                count = int(mask.sum())

                preview_label.configure(
                    text=(
                        f"Selected column: {column_var.get()}\n"
                        f"Total rows: {len(self.working_df):,}\n"
                        f"Rows with repeated values: {count:,}\n"
                        f"Rows remaining after removal: "
                        f"{len(self.working_df) - count:,}"
                    )
                )
            except Exception as exc:
                messagebox.showerror(
                    "Preview Failed",
                    str(exc),
                    parent=dialog
                )

        def remove_duplicates():
            column = column_var.get()

            try:
                mask = get_duplicate_mask()
                count = int(mask.sum())

                if count == 0:
                    messagebox.showinfo(
                        "No Duplicates",
                        f"No repeated values were found in '{column}'.",
                        parent=dialog
                    )
                    return

                confirmed = messagebox.askyesno(
                    "Confirm Removal",
                    f"Remove {count:,} row(s) with repeated values in "
                    f"'{column}'?\n\n"
                    "The first occurrence will be kept. All other data in "
                    "the removed rows will also be lost.\n\n"
                    "Changes will remain staged until you click Apply Changes.",
                    parent=dialog
                )

                if not confirmed:
                    return

                self.working_df = (
                    self.working_df.loc[~mask].copy()
                )

                self.issues = self._collect_issues()

                self.status_label.configure(
                    text=(
                        f"Staged removal of {count:,} row(s) with duplicate "
                        f"values in '{column}'. "
                        f"Working rows: {len(self.working_df):,}."
                    )
                )

                self.refresh_issue_display()

                messagebox.showinfo(
                    "Removal Complete",
                    f"Removed {count:,} row(s) with repeated values "
                    f"in '{column}'.",
                    parent=dialog
                )

                dialog.destroy()

            except Exception as exc:
                messagebox.showerror(
                    "Removal Failed",
                    str(exc),
                    parent=dialog
                )

        button_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        button_frame.grid(
            row=4, column=0, padx=20, pady=(10, 20), sticky="ew"
        )
        button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkButton(
            button_frame,
            text="Preview",
            command=preview_duplicates
        ).grid(row=0, column=0, padx=4, pady=4, sticky="ew")

        ctk.CTkButton(
            button_frame,
            text="Remove Duplicates",
            command=remove_duplicates,
            fg_color="#7C3AED",
            hover_color="#6D28D9"
        ).grid(row=0, column=1, padx=4, pady=4, sticky="ew")

        ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=dialog.destroy,
            fg_color="gray"
        ).grid(row=0, column=2, padx=4, pady=4, sticky="ew")

    def open_handle_missing_values(self):
        """Open tools for reviewing and handling actual missing values."""

        import customtkinter as ctk
        import pandas as pd
        from tkinter import messagebox

        if self.working_df is None or self.working_df.empty:
            messagebox.showwarning(
                "No Dataset",
                "Load a dataset before handling missing values.",
                parent=self
            )
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("Handle Missing Values")
        dialog.geometry("650x520")
        dialog.transient(self)
        dialog.grab_set()
        dialog.grid_columnconfigure(0, weight=1)

        columns = list(self.working_df.columns)

        ctk.CTkLabel(
            dialog,
            text="Handle Missing Values",
            font=ctk.CTkFont(size=22, weight="bold")
        ).grid(
            row=0,
            column=0,
            padx=20,
            pady=(20, 8),
            sticky="w"
        )

        ctk.CTkLabel(
            dialog,
            text=(
                "Choose a column and an action. Preview the result "
                "before applying it to your staged dataset."
            ),
            wraplength=600,
            justify="left"
        ).grid(
            row=1,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="w"
        )

        column_names = [str(column) for column in columns]

        ctk.CTkLabel(
            dialog,
            text="Select column:"
        ).grid(
            row=2,
            column=0,
            padx=20,
            pady=(5, 4),
            sticky="w"
        )

        selected_column = ctk.StringVar(
            value=column_names[0]
        )

        column_menu = ctk.CTkOptionMenu(
            dialog,
            variable=selected_column,
            values=column_names
        )
        column_menu.grid(
            row=3,
            column=0,
            padx=20,
            pady=4,
            sticky="ew"
        )

        ctk.CTkLabel(
            dialog,
            text="Choose an action:"
        ).grid(
            row=4,
            column=0,
            padx=20,
            pady=(12, 4),
            sticky="w"
        )

        actions = [
            "Preview Missing Values",
            "Convert Selected Markers to Missing Values",
            "Fill with Constant",
            "Fill with Mean",
            "Fill with Median",
            "Fill with Mode",
            "Remove Rows Missing in Selected Column",
            "Remove Rows with Any Missing Values"
        ]

        selected_action = ctk.StringVar(value=actions[0])

        action_menu = ctk.CTkOptionMenu(
            dialog,
            variable=selected_action,
            values=actions
        )
        action_menu.grid(
            row=5,
            column=0,
            padx=20,
            pady=4,
            sticky="ew"
        )

        ctk.CTkLabel(
            dialog,
            text="Constant value (used only for Fill with Constant):"
        ).grid(
            row=6,
            column=0,
            padx=20,
            pady=(12, 4),
            sticky="w"
        )

        constant_entry = ctk.CTkEntry(
            dialog,
            placeholder_text="Enter a value, e.g. 0 or Unknown"
        )
        constant_entry.grid(
            row=7,
            column=0,
            padx=20,
            pady=4,
            sticky="ew"
        )

        ctk.CTkLabel(
            dialog,
            text="Missing-value markers (comma-separated):"
        ).grid(
            row=8,
            column=0,
            padx=20,
            pady=(8, 4),
            sticky="w"
        )

        marker_entry = ctk.CTkEntry(
            dialog,
            placeholder_text="N/A, Unknown, -, ?"
        )
        marker_entry.insert(0, "N/A, NA, Unknown, -, ?")
        marker_entry.grid(
            row=9,
            column=0,
            padx=20,
            pady=4,
            sticky="ew"
        )

        result_label = ctk.CTkLabel(
            dialog,
            text="Select an action, then click Preview.",
            wraplength=600,
            justify="left",
            anchor="w"
        )
        result_label.grid(
            row=10,
            column=0,
            padx=20,
            pady=15,
            sticky="ew"
        )

        def get_column():
            """Return the original column label for the selected column."""
            selected_name = selected_column.get()

            for column in columns:
                if str(column) == selected_name:
                    return column

            raise ValueError("Please select a valid column.")

        def preview_action():
            try:
                column = get_column()
                action = selected_action.get()
                df = self.working_df
                missing_in_column = int(df[column].isna().sum())
                total_missing = int(df.isna().sum().sum())


                if action == "Convert Selected Markers to Missing Values":
                    markers_text = marker_entry.get().strip()

                    if not markers_text:
                        raise ValueError(
                            "Enter at least one missing-value marker."
                        )

                    markers = [
                        marker.strip().casefold()
                        for marker in markers_text.split(",")
                        if marker.strip()
                    ]

                    if not markers:
                        raise ValueError(
                            "Enter valid missing-value markers."
                        )

                    new_df = df.copy(deep=True)

                    column_values = new_df[column]

                    marker_mask = column_values.map(
                        lambda value: (
                            isinstance(value, str)
                            and value.strip().casefold() in markers
                        )
                    )

                    affected_count = int(marker_mask.sum())

                    result_label.configure(
                        text=(
                            f"Action: {action}\n"
                            f"Selected column: {column}\n"
                            f"Markers: {', '.join(markers)}\n"
                            f"Cells that will become missing: "
                            f"{affected_count}\n"
                            f"Missing cells already present: "
                            f"{int(df.isna().sum().sum())}\n\n"
                            "Preview only. No changes have been applied."
                        )
                    )
                    return

                if action == "Preview Missing Values":
                    result_label.configure(
                        text=(
                            f"Column: {column}\n"
                            f"Missing values in this column: "
                            f"{missing_in_column}\n"
                            f"Missing cells across the dataset: "
                            f"{total_missing}\n"
                            f"Rows in dataset: {len(df)}"
                        )
                    )
                    return

                if action == "Fill with Constant":
                    value = constant_entry.get()

                    if value == "":
                        messagebox.showwarning(
                            "Value Required",
                            "Enter a constant value first.",
                            parent=dialog
                        )
                        return

                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(value)

                elif action == "Fill with Mean":
                    numeric_values = pd.to_numeric(
                        df[column], errors="coerce"
                    )

                    if numeric_values.notna().sum() == 0:
                        raise ValueError(
                            "This column has no usable numeric values."
                        )

                    mean_value = numeric_values.mean()

                    if pd.isna(mean_value):
                        raise ValueError(
                            "A mean could not be calculated for this column."
                        )

                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(mean_value)

                elif action == "Fill with Median":
                    numeric_values = pd.to_numeric(
                        df[column], errors="coerce"
                    )

                    if numeric_values.notna().sum() == 0:
                        raise ValueError(
                            "This column has no usable numeric values."
                        )

                    median_value = numeric_values.median()

                    if pd.isna(median_value):
                        raise ValueError(
                            "A median could not be calculated for this column."
                        )

                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(median_value)

                elif action == "Fill with Mode":
                    modes = df[column].mode(dropna=True)

                    if modes.empty:
                        raise ValueError(
                            "This column has no non-missing value to use as "
                            "the mode."
                        )

                    mode_value = modes.iloc[0]
                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(mode_value)

                elif action == "Remove Rows Missing in Selected Column":
                    new_df = df.dropna(subset=[column]).copy()

                elif action == "Remove Rows with Any Missing Values":
                    new_df = df.dropna().copy()

                else:
                    raise ValueError("Please select a valid action.")

                removed_rows = len(df) - len(new_df)
                remaining_missing = int(new_df.isna().sum().sum())

                result_label.configure(
                    text=(
                        f"Action: {action}\n"
                        f"Missing values in selected column: "
                        f"{missing_in_column}\n"
                        f"Rows before: {len(df)}\n"
                        f"Rows after this action: {len(new_df)}\n"
                        f"Rows removed: {removed_rows}\n"
                        f"Missing cells remaining: {remaining_missing}\n\n"
                        "This is a preview. Your dataset has not been changed."
                    )
                )

            except Exception as error:
                messagebox.showerror(
                    "Cannot Preview Action",
                    str(error),
                    parent=dialog
                )

        def apply_action():
            try:
                column = get_column()
                action = selected_action.get()
                df = self.working_df

                if action == "Convert Selected Markers to Missing Values":
                    markers_text = marker_entry.get().strip()

                    if not markers_text:
                        raise ValueError(
                            "Enter at least one missing-value marker."
                        )

                    markers = [
                        marker.strip().casefold()
                        for marker in markers_text.split(",")
                        if marker.strip()
                    ]

                    if not markers:
                        raise ValueError(
                            "Enter valid missing-value markers."
                        )

                    new_df = df.copy(deep=True)

                    marker_mask = new_df[column].map(
                        lambda value: (
                            isinstance(value, str)
                            and value.strip().casefold() in markers
                        )
                    )

                    affected_count = int(marker_mask.sum())

                    if affected_count == 0:
                        messagebox.showinfo(
                            "No Matching Values",
                            "No values matching the selected markers "
                            "were found in this column.",
                            parent=dialog
                        )
                        return

                    new_df.loc[marker_mask, column] = pd.NA

                if action == "Preview Missing Values":
                    messagebox.showinfo(
                        "Preview Only",
                        "Choose a cleaning action before applying changes.",
                        parent=dialog
                    )
                    return

                if action == "Fill with Constant":
                    value = constant_entry.get()

                    if value == "":
                        raise ValueError(
                            "Enter a constant value first."
                        )

                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(value)

                elif action == "Fill with Mean":
                    numeric_values = pd.to_numeric(
                        df[column], errors="coerce"
                    )

                    if numeric_values.notna().sum() == 0:
                        raise ValueError(
                            "This column has no usable numeric values."
                        )

                    mean_value = numeric_values.mean()

                    if pd.isna(mean_value):
                        raise ValueError(
                            "A mean could not be calculated."
                        )

                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(mean_value)

                elif action == "Fill with Median":
                    numeric_values = pd.to_numeric(
                        df[column], errors="coerce"
                    )

                    if numeric_values.notna().sum() == 0:
                        raise ValueError(
                            "This column has no usable numeric values."
                        )

                    median_value = numeric_values.median()

                    if pd.isna(median_value):
                        raise ValueError(
                            "A median could not be calculated."
                        )

                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(median_value)

                elif action == "Fill with Mode":
                    modes = df[column].mode(dropna=True)

                    if modes.empty:
                        raise ValueError(
                            "This column has no non-missing value to use "
                            "as the mode."
                        )

                    new_df = df.copy(deep=True)
                    new_df[column] = new_df[column].fillna(
                        modes.iloc[0]
                    )

                elif action == "Remove Rows Missing in Selected Column":
                    new_df = df.dropna(subset=[column]).copy()

                elif action == "Remove Rows with Any Missing Values":
                    new_df = df.dropna().copy()

                else:
                    raise ValueError("Please select a valid action.")

                old_rows = len(df)
                new_rows = len(new_df)
                remaining_missing = int(new_df.isna().sum().sum())

                if not messagebox.askyesno(
                    "Confirm Changes",
                    (
                        f"Apply '{action}'?\n\n"
                        f"Rows before: {old_rows}\n"
                        f"Rows after: {new_rows}\n"
                        f"Missing cells remaining: {remaining_missing}\n\n"
                        "The changes will remain staged until you click "
                        "'Apply Changes' in the main window."
                    ),
                    parent=dialog
                ):
                    return

                self.working_df = new_df
                self.issues = self._collect_issues()
                self.refresh_issue_display()

                self.status_label.configure(
                    text=(
                        f"Missing-value action staged: {action}. "
                        "Click Apply Changes to commit."
                    )
                )

                dialog.destroy()

            except Exception as error:
                messagebox.showerror(
                    "Cannot Apply Action",
                    str(error),
                    parent=dialog
                )

        button_frame = ctk.CTkFrame(
            dialog,
            fg_color="transparent"
        )
        button_frame.grid(
            row=9,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )
        button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkButton(
            button_frame,
            text="Preview",
            command=preview_action
        ).grid(
            row=0,
            column=0,
            padx=4,
            pady=4,
            sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="Apply Action",
            command=apply_action,
            fg_color="#0F766E",
            hover_color="#115E59"
        ).grid(
            row=0,
            column=1,
            padx=4,
            pady=4,
            sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=dialog.destroy,
            fg_color="gray"
        ).grid(
            row=0,
            column=2,
            padx=4,
            pady=4,
            sticky="ew"
        )

    def ignore_selected(self):
        selected_items = self.tree.selection()

        if not selected_items:
            messagebox.showwarning(
                "No Issues Selected",
                "Please select one or more issues to ignore.",
                parent=self
            )
            return

        ignored_count = 0

        for item_id in selected_items:
            try:
                issue_index = int(item_id)
                issue = self.issues[issue_index]

                issue_key = self._issue_key(issue)

                if issue_key not in self.ignored:
                    self.ignored.add(issue_key)
                    ignored_count += 1

            except (ValueError, IndexError):
                continue

        self.status_label.configure(
            text=f"{ignored_count} issue(s) ignored for this review session."
        )

        self.refresh_issues()

    def preview_auto_clean(self):
        if not messagebox.askyesno(
            "Safe Auto Clean",
            "Run the conservative auto-clean rules on the working copy?\n\n"
            "This stages changes here only. Review the report before applying.",
            parent=self,
        ):
            return
        try:
            cleaned, report = self.cleaner.auto_clean(self.working_df)
            if cleaned is None or report.get("status") != "success":
                messagebox.showerror(
                    "Auto Clean Failed",
                    report.get("message", "Auto clean could not be completed."),
                    parent=self,
                )
                return
            self.working_df = cleaned
            self.auto_clean_report = report
            details = (
                f"Rows: {report.get('original_rows')} → {report.get('final_rows')}\n"
                f"Columns: {report.get('original_columns')} → {report.get('final_columns')}\n"
                f"Missing markers converted: {report.get('missing_markers_converted')}\n"
                f"Text spaces cleaned: {report.get('spaces_cleaned')}\n"
                f"Column names changed: {report.get('column_names_changed')}\n"
                f"Numeric columns converted: {', '.join(report.get('numeric_columns_converted', [])) or 'None'}\n"
                f"Date columns converted: {', '.join(report.get('date_columns_converted', [])) or 'None'}\n"
                f"Exact duplicates removed: {report.get('duplicates_removed')}\n"
                f"Missing values: {report.get('missing_values_before')} → "
                f"{report.get('missing_values_after')}\n\n"
                "These changes are still staged. Click Apply Changes to commit them."
            )
            messagebox.showinfo("Safe Auto Clean Preview", details, parent=self)
            self.ignored.clear()
            self.status_label.configure(text="Safe auto-clean changes staged for review.")
            self.refresh_issues()
        except Exception as exc:
            messagebox.showerror("Auto Clean Error", str(exc), parent=self)

    def apply_changes(self):
        if self.working_df.equals(self.original_df):
            messagebox.showinfo(
                "No Changes",
                "There are no staged changes to apply.",
                parent=self
            )
            return

        if not messagebox.askyesno(
            "Apply Cleaning Changes",
            f"Apply staged changes to the active dataset?\n\n"
            f"Rows: {len(self.original_df):,} → "
            f"{len(self.working_df):,}\n"
            f"Columns: {len(self.original_df.columns):,} → "
            f"{len(self.working_df.columns):,}\n\n"
            "This updates the dataset in InsightAI.",
            parent=self
        ):
            return

        try:
            self.on_apply(self.working_df.copy(deep=True))

            messagebox.showinfo(
                "Cleaning Applied",
                "Your cleaning changes have been applied successfully.\n\n"
                "The cleaning window will remain open so you can "
                "export your cleaned dataset.",
                parent=self
            )

            # Update the baseline to prevent the same changes
            # from being applied repeatedly.
            self.original_df = self.working_df.copy(deep=True)

            self.status_label.configure(
                text="Cleaning applied. Export your dataset before closing."
            )

        except Exception as exc:
            messagebox.showerror(
                "Apply Failed",
                f"The active dataset was not updated successfully:\n{exc}",
                parent=self
            )

    # ======================================================
    # EXPORT CLEANED DATASET
    # ======================================================

    def export_cleaned_dataset(self):
        """Export the current cleaned working copy to CSV or Excel."""

        if self.working_df is None or self.working_df.empty:
            messagebox.showwarning(
                "No Data",
                "There is no data available to export.",
                parent=self
            )
            return

        file_path = filedialog.asksaveasfilename(
            parent=self,
            title="Export Cleaned Dataset",
            defaultextension=".xlsx",
            initialfile="cleaned_dataset.xlsx",
            filetypes=[
                ("Excel Workbook", "*.xlsx"),
                ("CSV File", "*.csv")
            ]
        )

        # Stop if the user cancels the save dialog.
        if not file_path:
            return

        try:
            if file_path.lower().endswith(".csv"):
                self.working_df.to_csv(
                    file_path,
                    index=False,
                    encoding="utf-8-sig"
                )

            elif file_path.lower().endswith(".xlsx"):
                self.working_df.to_excel(
                    file_path,
                    index=False,
                    engine="openpyxl"
                )

            else:
                messagebox.showerror(
                    "Unsupported Format",
                    "Please choose an Excel (.xlsx) or CSV (.csv) file.",
                    parent=self
                )
                return

            messagebox.showinfo(
                "Export Successful",
                "Your cleaned dataset has been exported successfully!\n\n"
                f"File location:\n{file_path}",
                parent=self
            )

        except ImportError:
            messagebox.showerror(
                "Missing Dependency",
                "Excel export requires openpyxl.\n\n"
                "Install it using:\n"
                "pip install openpyxl",
                parent=self
            )

        except Exception as exc:
            messagebox.showerror(
                "Export Failed",
                f"Could not export the dataset:\n\n{exc}",
                parent=self
            )
