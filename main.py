import tkinter.messagebox as messagebox

from ui.app import InsightAIApp
from ui.pages.activation import LicenceActivationWindow

from licensing.device_id import get_device_id
from licensing.validator import LicenceValidator
from licensing.licence_storage import load_licence


def check_licence():
    """Check whether InsightAI has a valid activated licence."""

    try:
        validator = LicenceValidator()
        device_id = get_device_id()

        # Check for an existing saved licence.
        licence_data = load_licence()

        if licence_data is not None:
            result = validator.validate(
                licence_data,
                device_id
            )

            if result["valid"]:
                print("InsightAI licence verified successfully.")
                return True

        # No valid licence exists. Open the activation window.
        activation_window = LicenceActivationWindow()
        activation_window.run()

        # Check again after activation.
        if not activation_window.activation_successful:
            return False

        activated_licence = load_licence()

        if activated_licence is None:
            return False

        result = validator.validate(
            activated_licence,
            device_id
        )

        if result["valid"]:
            print("InsightAI licence activated successfully.")
            return True

        return False

    except Exception as error:
        messagebox.showerror(
            "InsightAI Licence Error",
            f"Unable to verify your licence:\n\n{error}"
        )
        return False


if __name__ == "__main__":

    # Verify the licence before opening the application.
    if check_licence():

        app = InsightAIApp()
        app.run()

    else:
        print("InsightAI startup cancelled: valid licence required.")