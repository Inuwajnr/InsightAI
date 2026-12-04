import customtkinter as ctk
from datetime import datetime, timezone

from licensing.licence_storage import load_licence


class LicenceInfoWindow(ctk.CTkToplevel):
    """Display InsightAI licence information."""

    def __init__(self, master=None):
        super().__init__(master)

        self.title("InsightAI - Licence Information")
        self.geometry("650x700")
        self.resizable(False, False)

        self.configure(fg_color="#F4F7FB")

        self.licence_data = load_licence()

        self.container = ctk.CTkFrame(
            self,
            corner_radius=15,
            fg_color="white"
        )
        self.container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )

        self.title_label = ctk.CTkLabel(
            self.container,
            text="InsightAI Offline",
            font=("Arial", 26, "bold"),
            text_color="#163A70"
        )
        self.title_label.pack(pady=(25, 5))

        self.heading_label = ctk.CTkLabel(
            self.container,
            text="Licence Information",
            font=("Arial", 19, "bold"),
            text_color="#333333"
        )
        self.heading_label.pack(pady=5)

        self.details_frame = ctk.CTkFrame(
            self.container,
            fg_color="#F4F7FB",
            corner_radius=10
        )
        self.details_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        if self.licence_data:
            self.display_licence()
        else:
            self.show_no_licence()

        self.close_button = ctk.CTkButton(
            self.container,
            text="Close",
            width=190,
            command=self.destroy
        )
        self.close_button.pack(pady=(5, 20))


    def get_support_status(self, expiry_date):
        """Determine whether updates and support are still active."""

        try:
            expiry = datetime.fromisoformat(expiry_date)

            # Treat dates without timezone information as UTC.
            if expiry.tzinfo is None:
                expiry = expiry.replace(tzinfo=timezone.utc)

            current_time = datetime.now(timezone.utc)

            if current_time <= expiry:
                return "Active"

            return "Expired"

        except (ValueError, TypeError):
            return "Invalid Date"


    def display_licence(self):
        """Display the saved licence details."""

        payload = self.licence_data.get("payload", {})

        # Determine the current updates and support status.
        support_status = self.get_support_status(
            payload.get("updates_support_until", "")
        )

        # The purchased software licence remains perpetual.
        licence_status = "Active - Perpetual Licence"

        details = [
            ("Licence Status", licence_status),
            ("Updates & Support Status", support_status),
            ("Customer Name", payload.get("customer_name", "N/A")),
            ("Customer Email", payload.get("customer_email", "N/A")),
            ("Licence Edition", payload.get("edition", "N/A")),
            ("Licence ID", payload.get("licence_id", "N/A")),
            ("Software Version", payload.get("licensed_version", "N/A")),
            ("Issued Date", payload.get("issued_at", "N/A")),
            (
                "Updates & Support Until",
                payload.get("updates_support_until", "N/A")
            ),
            ("Device ID", payload.get("device_id", "N/A")),
        ]

        for label, value in details:

            row = ctk.CTkFrame(
                self.details_frame,
                fg_color="transparent"
            )
            row.pack(
                fill="x",
                padx=15,
                pady=7
            )

            label_widget = ctk.CTkLabel(
                row,
                text=f"{label}:",
                font=("Arial", 12, "bold"),
                text_color="#163A70",
                width=190,
                anchor="w"
            )
            label_widget.pack(side="left")

            value_widget = ctk.CTkLabel(
                row,
                text=str(value),
                font=("Arial", 12),
                text_color="#333333",
                anchor="w",
                wraplength=330
            )
            value_widget.pack(
                side="left",
                fill="x",
                expand=True
            )

    def show_no_licence(self):
        """Display a message when no licence is available."""

        label = ctk.CTkLabel(
            self.details_frame,
            text="No licence information is available.",
            font=("Arial", 14),
            text_color="#666666"
        )
        label.pack(pady=40)