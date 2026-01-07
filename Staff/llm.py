import os
from dataclasses import dataclass
from huggingface_hub import InferenceClient

HF_MODEL = os.getenv("HF_MODEL") or "HuggingFaceH4/zephyr-7b-beta"

@dataclass
class HFChatLLM:
    client: InferenceClient
    model: str
    system_prompt: str = "Eres un asistente útil que responde en español."


    def predict(self, user_prompt: str, max_tokens: int = 256, temperature: float = 0.0) -> str:
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        # Usamos la API de chat (mismo enfoque que usaste)
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature
        )
        # Validación defensiva
        try:
            return resp.choices[0].message["content"].strip()
        except Exception:
        # Si cambia la respuesta, devolvemos el texto crudo (para debugging)
            return str(resp)