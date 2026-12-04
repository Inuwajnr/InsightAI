import json
import os
from copy import deepcopy


class SettingsManager:
    """Manage InsightAI preferences using local JSON storage."""

    DEFAULT_SETTINGS = {
        "appearance": "System",
        "accent_colour": "blue",
        "data": {
            "preview_rows": 100,
            "csv_delimiter": ",",
            "csv_encoding": "utf-8",
            "preferred_worksheet": None,
        },
        "export": {
            "format": "CSV",
            "output_folder": "",
            "csv_encoding": "utf-8",
        },
        "session": {
            "restore_previous_session": False,
            "recent_files": [],
        },
        "performance": {
            "memory_conscious_previews": True,
            "preview_rows": 100,
        },
        "privacy": {
            "offline_first": True,
        },
    }

    def __init__(self):
        app_data = os.environ.get("APPDATA")

        if app_data:
            base_directory = os.path.join(app_data, "InsightAI")
        else:
            base_directory = os.path.join(
                os.path.expanduser("~"),
                ".insightai"
            )

        self.config_directory = base_directory
        self.settings_file = os.path.join(
            self.config_directory,
            "settings.json"
        )

        os.makedirs(self.config_directory, exist_ok=True)

        self.settings = self.load_settings()

    def load_settings(self):
        """Load saved preferences or create defaults."""

        settings = deepcopy(self.DEFAULT_SETTINGS)

        if not os.path.isfile(self.settings_file):
            self._write_settings(settings)
            return settings

        try:
            with open(
                self.settings_file,
                "r",
                encoding="utf-8"
            ) as file:
                saved_settings = json.load(file)

            if isinstance(saved_settings, dict):
                self._merge_settings(settings, saved_settings)

        except (OSError, json.JSONDecodeError):
            # Preserve the existing file; use safe defaults in memory.
            pass

        return settings

    @staticmethod
    def _merge_settings(defaults, saved):
        """Merge saved values without discarding new default keys."""

        for key, value in saved.items():
            if key not in defaults:
                continue

            if isinstance(defaults[key], dict) and isinstance(value, dict):
                SettingsManager._merge_settings(defaults[key], value)
            elif not isinstance(defaults[key], dict):
                defaults[key] = value

    def get(self, key, default=None):
        """Read a top-level setting."""

        return self.settings.get(key, default)

    def get_section(self, section):
        """Return a copy of a settings section."""

        value = self.settings.get(section, {})
        return deepcopy(value) if isinstance(value, dict) else {}

    def set(self, key, value):
        """Update and save a top-level setting."""

        self.settings[key] = value
        self.save_settings()

    def update_section(self, section, values):
        """Update and save values within a settings section."""

        if section not in self.settings:
            raise KeyError(f"Unknown settings section: {section}")

        if not isinstance(self.settings[section], dict):
            raise ValueError(f"{section} is not a settings section")

        if not isinstance(values, dict):
            raise TypeError("Section values must be provided as a dictionary")

        self.settings[section].update(values)
        self.save_settings()

    def save_settings(self):
        """Write preferences to local JSON storage."""

        self._write_settings(self.settings)

    def _write_settings(self, settings):
        temporary_file = self.settings_file + ".tmp"

        with open(
            temporary_file,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(settings, file, indent=4, ensure_ascii=False)

        os.replace(temporary_file, self.settings_file)

    def reset_settings(self):
        """Restore defaults without touching datasets or other files."""

        self.settings = deepcopy(self.DEFAULT_SETTINGS)
        self.save_settings()
        return deepcopy(self.settings)