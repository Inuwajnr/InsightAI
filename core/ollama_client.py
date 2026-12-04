import requests


class OllamaClient:
    """Client for communicating with the local Ollama server."""

    AVAILABLE_MODELS = {
        "Fast": "qwen3:4b",
        "Advanced": "qwen3:8b",
    }

    def __init__(
        self,
        model="qwen3:8b",
        base_url="http://localhost:11434",
    ):
        self.model = model
        self.base_url = base_url.rstrip("/")

    def set_model(self, model):
        """Select the AI model."""
        self.model = self.AVAILABLE_MODELS.get(model, model)

    def get_model(self):
        """Return the currently selected model."""
        return self.model

    def generate(self, prompt):
        """Generate a response using Ollama."""

        url = f"{self.base_url}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "think": False,
            "keep_alive": "30m",
            "options": {
                "temperature": 0.2,
                "num_predict": 150,
            },
        }

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=(10, 300),
            )

            response.raise_for_status()

            data = response.json()

            return data.get("response", "").strip()

        except requests.exceptions.ConnectionError as exc:
            raise RuntimeError(
                "Cannot connect to Ollama. Make sure Ollama is running."
            ) from exc

        except requests.exceptions.Timeout as exc:
            raise RuntimeError(
                f"Ollama timed out while using {self.model}."
            ) from exc

        except requests.exceptions.HTTPError as exc:
            raise RuntimeError(
                f"Ollama error: {response.text}"
            ) from exc

        except ValueError as exc:
            raise RuntimeError(
                "Ollama returned an invalid response."
            ) from exc