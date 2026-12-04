import base64
import json
import re
import uuid
from datetime import datetime
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization



# ==========================================
# LICENCE CONFIGURATION
# ==========================================

PRODUCT_ID = "INSIGHTAI_OFFLINE"
PRODUCT_VERSION = "1.0.1"

PUBLIC_KEY_FILE = Path(__file__).resolve().parent / "public_key.pem"


# ==========================================
# LICENCE VALIDATOR
# ==========================================

class LicenceValidator:
    """Verify digitally signed InsightAI licences."""

    def __init__(self):

        self.public_key = self._load_public_key()

    def _load_public_key(self):
        """Load the public key used to verify licences."""

        if not PUBLIC_KEY_FILE.exists():
            raise FileNotFoundError(
                "InsightAI public verification key was not found."
            )

        public_key = serialization.load_pem_public_key(
            PUBLIC_KEY_FILE.read_bytes()
        )

        if public_key.__class__.__name__ != "Ed25519PublicKey":
            raise ValueError(
                "Invalid public key type. Ed25519 is required."
            )

        return public_key

    @staticmethod
    def _canonical_json(payload):
        """Convert licence data into a consistent JSON representation."""

        return json.dumps(
            payload,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False
        ).encode("utf-8")

    def validate(self, licence_data, current_device_id):
        """
        Verify licence authenticity and device binding.

        Returns:
            dict: Validation result and licence information.
        """

        try:

            if not isinstance(licence_data, dict):
                return self._failure("Invalid licence format.")

            payload = licence_data.get("payload")
            signature_text = licence_data.get("signature")

            if not isinstance(payload, dict):
                return self._failure("Licence information is missing.")

            if not isinstance(signature_text, str):
                return self._failure("Licence signature is missing.")

            # Decode the digital signature.
            try:
                signature = base64.b64decode(
                    signature_text,
                    validate=True
                )
            except Exception:
                return self._failure("Invalid licence signature format.")

            # Verify the digital signature.
            try:
                self.public_key.verify(
                    signature,
                    self._canonical_json(payload)
                )
            except InvalidSignature:
                return self._failure(
                    "Licence signature verification failed."
                )

            # Check product identity.
            if payload.get("product_id") != PRODUCT_ID:
                return self._failure(
                    "This licence does not belong to InsightAI Offline."
                )

            # Check the licensed software version.
            if payload.get("licensed_version") != PRODUCT_VERSION:
                return self._failure(
                    "This licence does not cover this software version."
                )

            # Check required customer information.
            required_fields = [
                "licence_id",
                "customer_name",
                "customer_email",
                "edition",
                "issued_at",
                "updates_support_until",
            ]

            for field in required_fields:
                if not payload.get(field):
                    return self._failure(
                        f"Licence information is incomplete: {field}"
                    )
                
            # Validate licence edition.
            allowed_editions = {
                "Student",
                "Personal",
                "Professional",
                "Business",
            }

            if payload.get("edition") not in allowed_editions:
                return self._failure(
                    "Invalid licence edition."
                )
            
            # Validate licence timestamp formats.
            date_fields = [
                "issued_at",
                "updates_support_until",
            ]

            for field in date_fields:
                try:
                    datetime.fromisoformat(payload.get(field))
                except (ValueError, TypeError):
                    return self._failure(
                        f"Invalid licence date: {field}"
                    )

            # Validate customer information data types.
            string_fields = [
                "licence_id",
                "customer_name",
                "customer_email",
                "edition",
                "issued_at",
                "updates_support_until",
                "device_id",
                "product_id",
                "licensed_version",
            ]

            for field in string_fields:
                if not isinstance(payload.get(field), str):
                    return self._failure(
                        f"Invalid licence information type: {field}"
                    )
                
            # Validate customer email format.
            email = payload.get("customer_email", "").strip()

            if (
                "@" not in email
                or "." not in email.split("@")[-1]
                or email.startswith("@")
                or email.endswith("@")
            ):
                return self._failure(
                    "Invalid customer email address."
                )
            
            # Validate licence ID format.
            try:
                uuid.UUID(payload.get("licence_id"))
            except (ValueError, TypeError, AttributeError):
                return self._failure(
                    "Invalid licence ID format."
                )
            
            # Validate device ID format.
            device_id = payload.get("device_id", "")

            device_id_pattern = (
                r"^[A-F0-9]{8}-"
                r"[A-F0-9]{8}-"
                r"[A-F0-9]{8}-"
                r"[A-F0-9]{8}$"
            )

            if not re.fullmatch(
                device_id_pattern,
                device_id
            ):
                return self._failure(
                    "Invalid device ID format."
                )

            # Check device binding after validating device ID format.
            if device_id != current_device_id:
                return self._failure(
                    "This licence is registered to another computer."
                )

            # Licence is valid.
            return {
                "valid": True,
                "message": "Licence successfully verified.",
                "licence": payload
            }

        except Exception as error:
            print(
                f"[Licence Validation Error] {type(error).__name__}: {error}"
            )

            return self._failure(
                "An error occurred while validating the licence."
            )

    @staticmethod
    def _failure(message):
        """Return a standard failed-validation response."""

        return {
            "valid": False,
            "message": message,
            "licence": None
        }