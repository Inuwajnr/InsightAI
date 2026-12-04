import customtkinter as ctk

from tkinter import filedialog, messagebox

from licensing.device_id import get_device_id
from licensing.validator import LicenceValidator
from licensing.licence_storage import save_licence


class LicenceActivationWindow(ctk.CTk):
    """InsightAI Offline licence activation window."""

    def __init__(self):
        super().__init__()

        self.title("InsightAI Offline - Licence Activation")
        self.geometry("650x520")
        self.resizable(False, False)

        self.activation_successful = False
        self.device_id = get_device_id()

        # Configure window appearance.
        self.configure(fg_color="#F4F7FB")

        # Main container.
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

        # Application title.
        self.title_label = ctk.CTkLabel(
            self.container,
            text="InsightAI Offline",
            font=("Arial", 27, "bold"),
            text_color="#163A70"
        )
        self.title_label.pack(pady=(25, 5))

        # Activation heading.
        self.heading_label = ctk.CTkLabel(
            self.container,
            text="Software Activation",
            font=("Arial", 19, "bold"),
            text_color="#333333"
        )
        self.heading_label.pack(pady=5)

        # Instructions.
        self.instruction_label = ctk.CTkLabel(
            self.container,
            text=(
                "Your computer requires a valid licence.\n"
                "Send the Device ID below to Mega-City-Tech-Hub "
                "to request activation."
            ),
            font=("Arial", 12),
            text_color="#666666",
            wraplength=520,
            justify="center"
        )
        self.instruction_label.pack(pady=15)

        # Device ID label.
        self.device_label = ctk.CTkLabel(
            self.container,
            text="YOUR DEVICE ID",
            font=("Arial", 12, "bold"),
            text_color="#163A70"
        )
        self.device_label.pack(pady=(10, 5))

        # Device ID display.
        self.device_entry = ctk.CTkEntry(
            self.container,
            width=450,
            height=40,
            font=("Consolas", 14),
            justify="center"
        )
        self.device_entry.pack(pady=5)

        self.device_entry.insert(0, self.device_id)
        self.device_entry.configure(state="readonly")

        # Copy Device ID button.
        self.copy_button = ctk.CTkButton(
            self.container,
            text="Copy Device ID",
            width=180,
            command=self.copy_device_id
        )
        self.copy_button.pack(pady=10)

        # Import licence button.
        self.import_button = ctk.CTkButton(
            self.container,
            text="Import Licence File",
            width=220,
            height=42,
            fg_color="#163A70",
            hover_color="#24569A",
            command=self.import_licence
        )
        self.import_button.pack(pady=20)

        # Status message.
        self.status_label = ctk.CTkLabel(
            self.container,
            text="Waiting for licence activation.",
            font=("Arial", 12),
            text_color="#777777"
        )
        self.status_label.pack(pady=5)

        # Support information.
        self.support_label = ctk.CTkLabel(
            self.container,
            text="Support: megacitytechhub@gmail.com",
            font=("Arial", 11),
            text_color="#666666"
        )
        self.support_label.pack(side="bottom", pady=20)

        self.protocol("WM_DELETE_WINDOW", self.close_window)

    def copy_device_id(self):
        """Copy the Device ID to the clipboard."""

        self.clipboard_clear()
        self.clipboard_append(self.device_id)

        self.status_label.configure(
            text="Device ID copied successfully.",
            text_color="#16803C"
        )

    def import_licence(self):
        """Import and verify a customer licence file."""

        licence_path = filedialog.askopenfilename(
            parent=self,
            title="Select InsightAI Licence",
            filetypes=[
                ("InsightAI Licence", "*.json"),
                ("JSON Files", "*.json"),
                ("All Files", "*.*")
            ]
        )

        if not licence_path:
            return

        try:
            import json
            from pathlib import Path

            licence_data = json.loads(
                Path(licence_path).read_text(
                    encoding="utf-8"
                )
            )

            validator = LicenceValidator()

            result = validator.validate(
                licence_data,
                self.device_id
            )

            if not result["valid"]:
                self.status_label.configure(
                    text="Licence verification failed.",
                    text_color="#CC3333"
                )

                messagebox.showerror(
                    "Activation Failed",
                    result["message"],
                    parent=self
                )
                return

            # Save the verified licence.
            save_licence(licence_data)

            self.activation_successful = True

            self.status_label.configure(
                text="Licence activated successfully!",
                text_color="#16803C"
            )

            messagebox.showinfo(
                "Activation Successful",
                (
                    "Your InsightAI licence has been activated.\n\n"
                    "The application is ready to use."
                ),
                parent=self
            )

            self.destroy()

        except Exception as error:
            messagebox.showerror(
                "Activation Error",
                f"Unable to activate licence:\n\n{error}",
                parent=self
            )

    def close_window(self):
        """Close the activation window."""

        self.activation_successful = False
        self.destroy()

    def run(self):
        """Display the activation window and return its result."""

        self.mainloop()
        return self.activation_successful