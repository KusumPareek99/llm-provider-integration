class GeminiProvider(LLMProvider):

  def generate(self, prompt: str) -> str:
    return f"[GEMINI] response to {prompt}"