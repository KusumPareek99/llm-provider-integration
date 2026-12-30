class MockProvider(LLMProvider):
  def __init__(self, response : str ) -> None:
    self.prompts = list()
    self.response = response

  def generate(self, prompt: str) -> str:
    self.prompts.append(prompt)
    return f"{self.response}"