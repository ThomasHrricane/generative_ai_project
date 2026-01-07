"""Example: Prompt chaining for complex tasks."""

import os
from src.llm import GPTClient
from src.prompt_engineering import PromptChain

def main():
    api_key = os.getenv("OPENAI_API_KEY")
    client = GPTClient(api_key=api_key)
    
    # Create a chain for article writing
    chain = PromptChain(client)
    
    chain.add_step(
        name="outline",
        prompt_template="Create an outline for an article about: {topic}"
    )
    
    chain.add_step(
        name="draft",
        prompt_template="Based on this outline:\n{outline}\n\nWrite a short article."
    )
    
    chain.add_step(
        name="summary",
        prompt_template="Summarize this article in 2-3 sentences:\n{draft}"
    )
    
    # Run the chain
    results = chain.run({"topic": "The future of AI in healthcare"})
    
    print("=== Outline ===")
    print(results["outline"])
    print("\n=== Draft ===")
    print(results["draft"])
    print("\n=== Summary ===")
    print(results["summary"])


if __name__ == "__main__":
    main()
