"""Token counting utilities."""

import tiktoken
from typing import Optional


class TokenCounter:
    """Count tokens for various models."""
    
    def __init__(self, model: str = "gpt-4"):
        self.model = model
        try:
            self.encoding = tiktoken.encoding_for_model(model)
        except KeyError:
            self.encoding = tiktoken.get_encoding("cl100k_base")
    
    def count(self, text: str) -> int:
        """Count tokens in a text string."""
        return len(self.encoding.encode(text))
    
    def count_messages(self, messages: list) -> int:
        """Count tokens in a list of messages."""
        total = 0
        for message in messages:
            total += 4  # message overhead
            for key, value in message.items():
                total += self.count(str(value))
        total += 2  # priming tokens
        return total
