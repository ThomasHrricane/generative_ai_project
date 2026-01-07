"""Example: Basic text completion with GPT."""

import os
from src.llm import GPTClient
from src.utils import setup_logger

# Setup
logger = setup_logger("basic_completion")

def main():
    # Initialize client
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Please set OPENAI_API_KEY environment variable")
    
    client = GPTClient(api_key=api_key, model="gpt-4")
    
    # Generate response
    prompt = "Explain the concept of embeddings in machine learning in simple terms."
    
    logger.info(f"Sending prompt: {prompt[:50]}...")
    response = client.generate(prompt)
    
    logger.info("Response received:")
    print(response)


if __name__ == "__main__":
    main()
