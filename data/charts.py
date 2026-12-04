import pandas as pd
from matplotlib.ticker import FuncFormatter


class ChartGenerator:

    # ==========================================
    # Prepare Data
    # ==========================================

    def _prepare_grouped_data(self, df, x_col, y_col):

        data = df.copy()

        data[y_col] = pd.to_numeric(
            data[y_col],
            errors="coerce"
        )

        data = data.dropna(
            subset=[x_col, y_col]
        )

        grouped = (
            data.groupby(x_col)[y_col]
            .sum()
            .sort_values(ascending=False)
        )

        return grouped

    # ==========================================
    # Common Style
    # ==========================================

    def _style_chart(self, ax, title, xlabel="", ylabel=""):

        ax.set_title(
            title,
            fontsize=18,
            fontweight="bold",
            pad=18
        )

        ax.set_xlabel(
            xlabel,
            fontsize=12,
            fontweight="bold"
        )

        ax.set_ylabel(
            ylabel,
            fontsize=12,
            fontweight="bold"
        )

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.30
        )

        ax.set_axisbelow(True)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.tick_params(
            axis="x",
            labelrotation=20,
            labelsize=10
        )

        ax.tick_params(
            axis="y",
            labelsize=10
        )

        # Format numbers with commas
        ax.yaxis.set_major_formatter(
            FuncFormatter(lambda x, p: f"{x:,.0f}")
        )

    # ==========================================
    # Bar Chart
    # ==========================================

    def bar_chart(
        self,
        ax,
        df,
        x_col,
        y_col,
        top_n="10"
        ):

        ax.clear()

        grouped = self._prepare_grouped_data(
            df,
            x_col,
            y_col
        )

        if grouped.empty:
            raise ValueError(
                "No data available for the selected columns."
            )

        # Limit to Top N categories
        if top_n != "All":
            grouped = grouped.head(int(top_n))

        # Make sure the data is sorted consistently
        grouped = grouped.copy()

        labels = [
            str(value)
            for value in grouped.index
        ]

        values = grouped.values.astype(float)

        # ==========================================================
        # MANY CATEGORIES → HORIZONTAL BAR CHART
        # ==========================================================

        if len(grouped) > 8:

            import numpy as np

            positions = np.arange(len(labels))

            bars = ax.barh(
                positions,
                values,
                color="#3B82F6",
                height=0.6
            )

            ax.set_yticks(positions)

            ax.set_yticklabels(
                [
                    label[:25] + "..."
                    if len(label) > 25
                    else label
                    for label in labels
                ]
            )

            ax.invert_yaxis()

            ax.set_xlabel(
                y_col,
                fontsize=12,
                fontweight="bold"
            )

            ax.set_ylabel(
                x_col,
                fontsize=12,
                fontweight="bold"
            )

            ax.set_title(
                f"Total {y_col} by {x_col}",
                fontsize=18,
                fontweight="bold",
                pad=20
            )

            ax.xaxis.set_major_formatter(
                FuncFormatter(
                    lambda x, p: f"{x:,.0f}"
                )
            )

            ax.bar_label(
                bars,
                labels=[
                    f"{value:,.0f}"
                    for value in values
                ],
                padding=3,
                fontsize=8,
                fontweight="bold"
            )

            ax.grid(
                axis="x",
                linestyle="--",
                alpha=0.3
            )

        # ==========================================================
        # FEW CATEGORIES → VERTICAL BAR CHART
        # ==========================================================

        else:

            import numpy as np

            positions = np.arange(len(labels))

            bars = ax.bar(
                positions,
                values,
                color="#3B82F6",
                width=0.65
            )

            # Explicitly control category positions
            ax.set_xticks(positions)

            ax.set_xticklabels(
                labels,
                rotation=30,
                ha="right",
                fontsize=10
            )

            ax.set_xlabel(
                x_col,
                fontsize=12,
                fontweight="bold"
            )

            ax.set_ylabel(
                y_col,
                fontsize=12,
                fontweight="bold"
            )

            ax.set_title(
                f"Total {y_col} by {x_col}",
                fontsize=14,
                fontweight="bold",
                pad=10
            )

            ax.yaxis.set_major_formatter(
                FuncFormatter(
                    lambda x, p: f"{x:,.0f}"
                )
            )

            ax.bar_label(
                bars,
                labels=[
                    f"{value:,.0f}"
                    for value in values
                ],
                padding=4,
                fontsize=8,
                fontweight="bold"
            )

            ax.grid(
                axis="y",
                linestyle="--",
                alpha=0.3
            )

        # ==========================================================
        # CLEAN AXES
        # ==========================================================

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.tick_params(
            axis="y",
            labelsize=10
        )

        ax.figure.canvas.draw_idle()

    # ==========================================
    # Column Chart
    # ==========================================

    def column_chart(
        self,
        ax,
        df,
        x_col,
        y_col,
        top_n="10"
    ):

        ax.clear()

        grouped = self._prepare_grouped_data(
            df,
            x_col,
            y_col
        )

        if grouped.empty:
            raise ValueError(
                "No data available."
            )

        if top_n != "All":
            grouped = grouped.head(
                int(top_n)
            )

        bars = ax.bar(
            grouped.index.astype(str),
            grouped.values,
            color="#10B981",
            width=0.65
        )

        ax.set_title(
            f"Total {y_col} by {x_col}",
            fontsize=18,
            fontweight="bold",
            pad=20
        )

        ax.set_xlabel(
            x_col,
            fontsize=12,
            fontweight="bold"
        )

        ax.set_ylabel(
            y_col,
            fontsize=12,
            fontweight="bold"
        )

        ax.tick_params(
            axis="x",
            rotation=35
        )

        ax.yaxis.set_major_formatter(
            FuncFormatter(
                lambda x, p: f"{x:,.0f}"
            )
        )

        ax.bar_label(
            bars,
            labels = [
                f"{v:,.0f}"
                for v in grouped.values
            ],
            padding=8,
            fontsize=8,
            fontweight="bold"
        )

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.3
        )

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    # ==========================================
    # Line Chart
    # ==========================================

    # ==========================================
    # Line Chart
    # ==========================================

    def line_chart(
        self,
        ax,
        df,
        x_col,
        y_col,
        top_n="10"
    ):

        ax.clear()

        # ------------------------------------------
        # Prepare the grouped data
        # ------------------------------------------
        grouped = self._prepare_grouped_data(
            df,
            x_col,
            y_col
        )

        if grouped.empty:
            raise ValueError(
                "No data available for the selected columns."
            )

        # ------------------------------------------
        # Date-based line chart
        # ------------------------------------------
        if pd.api.types.is_datetime64_any_dtype(
            grouped.index
        ):

            # Dates must always be chronological
            grouped = grouped.sort_index()

            # For dates, Top N means the most recent
            # N dates rather than the highest sales dates.
            if top_n != "All":

                grouped = grouped.tail(
                    int(top_n)
                )

        # ------------------------------------------
        # Normal categorical line chart
        # ------------------------------------------
        else:

            if top_n != "All":

                grouped = grouped.head(
                    int(top_n)
                )

        # ------------------------------------------
        # Draw line
        # ------------------------------------------
        ax.plot(
            grouped.index,
            grouped.values,
            marker="o",
            linewidth=3,
            color="#3B82F6"
        )

        # ------------------------------------------
        # Add value labels
        # ------------------------------------------
        for x, y in zip(
            grouped.index,
            grouped.values
        ):

            ax.annotate(
                f"{y:,.0f}",
                (x, y),
                xytext=(0, 8),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=8
            )

        # ------------------------------------------
        # Format chart
        # ------------------------------------------
        self._style_chart(
            ax,
            f"Trend of {y_col}",
            x_col,
            y_col
        )

        # ------------------------------------------
        # Date formatting
        # ------------------------------------------
        if pd.api.types.is_datetime64_any_dtype(
            grouped.index
        ):

            import matplotlib.dates as mdates

            ax.xaxis.set_major_locator(
                mdates.AutoDateLocator()
            )

            ax.xaxis.set_major_formatter(
                mdates.DateFormatter("%d %b %Y")
            )

            ax.tick_params(
                axis="x",
                rotation=35
            )

        ax.figure.tight_layout()

    # ==========================================
    # Scatter Plot
    # ==========================================

    def scatter_plot(self, ax, df, x_col, y_col):

        ax.clear()

        data = df.copy()

        data[x_col] = pd.to_numeric(
            data[x_col],
            errors="coerce"
        )

        data[y_col] = pd.to_numeric(
            data[y_col],
            errors="coerce"
        )

        data = data.dropna(
            subset=[x_col, y_col]
        )

        if data.empty:
            raise ValueError(
                "Scatter Plot requires two numeric columns."
            )

        ax.scatter(
            data[x_col],
            data[y_col],
            alpha=0.7,
            color="#3B82F6"
        )

        self._style_chart(
            ax,
            f"{y_col} vs {x_col}",
            x_col,
            y_col
        )

    # ==========================================
    # Pie Chart
    # ==========================================

    def pie_chart(
        self,
        ax,
        df,
        category_col,
        palette="Default"
        
        ):

        ax.clear()

        counts = (
            df[category_col]
            .value_counts()
            .head(8)
        )

        if counts.empty:
            raise ValueError(
                "No data available for the selected category."
            )

        # ----------------------------------------
        # Pie Chart Color Palettes
        # ----------------------------------------

        palettes = {

            "Default": [
                "#3B82F6",
                "#22C55E",
                "#F97316",
                "#8B5CF6",
                "#EF4444",
                "#06B6D4",
                "#D8BC67",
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

            "Gray": [
                "#1F2937",
                "#374151",
                "#4B5563",
                "#6B7280",
                "#9CA3AF",
                "#D1D5DB",
                "#E5E7EB"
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

        colors = palettes.get(
            palette,
            palettes["Default"]
        )

        # Use only as many colors as there are slices
        colors = colors[:len(counts)]

        # ----------------------------------------
        # Draw Pie Chart
        # ----------------------------------------

        counts.plot(
            kind="pie",
            autopct="%1.1f%%",
            startangle=90,
            ax=ax,
            colors=colors
        )

        ax.set_ylabel("")

        ax.set_title(
            f"{category_col} Distribution",
            fontsize=18,
            fontweight="bold"
        )

        ax.figure.canvas.draw_idle()

    # ==========================================
    # Histogram
    # ==========================================

    def histogram(self, ax, df, numeric_col):

        ax.clear()

        data = pd.to_numeric(
            df[numeric_col],
            errors="coerce"
        ).dropna()

        if data.empty:
            raise ValueError(
                "Selected column contains no numeric values."
            )

        ax.hist(
            data,
            bins=20,
            color="#3B82F6",
            edgecolor="black"
        )

        self._style_chart(
            ax,
            f"{numeric_col} Distribution",
            numeric_col,
            "Frequency"
        )