class OpenAIProvider(LLMProvider):

  def generate(self, prompt: str) -> str:
    return f"[OpenAI] response to {prompt}"