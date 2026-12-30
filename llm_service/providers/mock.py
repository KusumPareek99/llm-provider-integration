
from typing import Any

from .base import LLMProvider


class MockProvider(LLMProvider):

""" Accepts a list of responses and exceptions as script.
    Records every prompt in self.prompts.
    Returns the next scripted response on each call.
    Raises the next item if it is an exception.
    Raises RuntimeError when the script is exhausted."""
    
    def __init__(self, script: list[str | Exception]) -> None:
        self.prompts: list[str] = []
        self.script = list(script)
        self.call_index = 0

    def generate(self, prompt: str) -> str:
        self.prompts.append(prompt)

        if self.call_index >= len(self.script):
            raise RuntimeError("MockProvider script exhausted.")

        response = self.script[self.call_index]
        self.call_index += 1

        if isinstance(response, Exception):
            raise response

        return response
