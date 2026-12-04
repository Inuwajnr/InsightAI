
class AccentManager:
    """Manage InsightAI's custom accent colours."""

    ACCENT_COLOURS = {
        "Blue": "#3B8ED0",
        "Green": "#2CC985",
        "Dark Blue": "#1F538D",
        "Red": "#E74C3C",
        "Purple": "#9B59B6",
        "Orange": "#E67E22",
        "Pink": "#E84393",
        "Cyan": "#00BCD4",
        "Teal": "#009688",
        "Gold": "#D4AC0D",
    }

    DEFAULT_ACCENT = "Blue"

    @classmethod
    def get_colour(cls, name):
        """Return the hexadecimal value for a colour name."""
        return cls.ACCENT_COLOURS.get(
            name,
            cls.ACCENT_COLOURS[cls.DEFAULT_ACCENT]
        )

    @classmethod
    def get_names(cls):
        """Return all available accent-colour names."""
        return list(cls.ACCENT_COLOURS.keys())