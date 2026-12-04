import hashlib
import winreg


PRODUCT_ID = "INSIGHTAI_OFFLINE"


def get_device_id():
    """
    Generate a stable device identifier for InsightAI.

    Uses the Windows MachineGuid and hashes it before returning
    the identifier.
    """

    registry_path = r"SOFTWARE\Microsoft\Cryptography"

    try:
        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            registry_path
        ) as registry_key:

            machine_guid, _ = winreg.QueryValueEx(
                registry_key,
                "MachineGuid"
            )

        if not machine_guid:
            raise ValueError("Windows MachineGuid is empty.")

        # Combine the product identifier and machine identifier.
        device_information = (
            f"{PRODUCT_ID}:{machine_guid}"
        )

        # Generate a SHA-256 hash.
        device_hash = hashlib.sha256(
            device_information.encode("utf-8")
        ).hexdigest().upper()

        # Return a readable device identification code.
        return "-".join(
            device_hash[index:index + 8]
            for index in range(0, 32, 8)
        )

    except Exception as error:
        raise RuntimeError(
            f"Unable to generate device ID: {error}"
        ) from error