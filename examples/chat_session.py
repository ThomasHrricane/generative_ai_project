"""Example: Chat session with conversation history."""

import os
from src.llm import GPTClient
from src.utils import setup_logger

logger = setup_logger("chat_session")


class ChatSession:
    """Manage a chat session with history."""
    
    def __init__(self, client, system_prompt: str = "You are a helpful assistant."):
        self.client = client
        self.messages = [{"role": "system", "content": system_prompt}]
    
    def send(self, user_message: str) -> str:
        """Send a message and get a response."""
        self.messages.append({"role": "user", "content": user_message})
        response = self.client.chat(self.messages)
        self.messages.append({"role": "assistant", "content": response})
        return response


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Please set OPENAI_API_KEY environment variable")
    
    client = GPTClient(api_key=api_key)
    session = ChatSession(client, "You are a Python expert.")
    
    # Multi-turn conversation
    questions = [
        "What is a decorator in Python?",
        "Can you give me a simple example?",
        "How would I use this for caching?"
    ]
    
    for question in questions:
        logger.info(f"User: {question}")
        response = session.send(question)
        logger.info(f"Assistant: {response[:100]}...")
        print(f"\nQ: {question}\nA: {response}\n")


if __name__ == "__main__":
    main()
