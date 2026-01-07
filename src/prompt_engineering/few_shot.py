"""Few-shot prompting utilities."""

from typing import List, Dict, Any


class FewShotPrompt:
    """Few-shot prompt builder with examples."""
    
    def __init__(
        self,
        instruction: str,
        examples: List[Dict[str, str]] = None,
        input_key: str = "input",
        output_key: str = "output"
    ):
        self.instruction = instruction
        self.examples = examples or []
        self.input_key = input_key
        self.output_key = output_key
    
    def add_example(self, input_text: str, output_text: str) -> None:
        """Add an example to the prompt."""
        self.examples.append({
            self.input_key: input_text,
            self.output_key: output_text
        })
    
    def format(self, query: str) -> str:
        """Format the complete few-shot prompt."""
        parts = [self.instruction, ""]
        
        for i, example in enumerate(self.examples, 1):
            parts.append(f"Example {i}:")
            parts.append(f"Input: {example[self.input_key]}")
            parts.append(f"Output: {example[self.output_key]}")
            parts.append("")
        
        parts.append("Now, please respond to:")
        parts.append(f"Input: {query}")
        parts.append("Output:")
        
        return "\n".join(parts)
