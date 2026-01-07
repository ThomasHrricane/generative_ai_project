"""Prompt chaining utilities."""

from typing import List, Callable, Any, Dict
from dataclasses import dataclass


@dataclass
class ChainStep:
    """A single step in a prompt chain."""
    name: str
    prompt_template: str
    processor: Callable[[str], Dict[str, Any]] = None


class PromptChain:
    """Chain multiple prompts together."""
    
    def __init__(self, llm_client):
        self.llm_client = llm_client
        self.steps: List[ChainStep] = []
        self.results: Dict[str, Any] = {}
    
    def add_step(
        self,
        name: str,
        prompt_template: str,
        processor: Callable[[str], Dict[str, Any]] = None
    ) -> "PromptChain":
        """Add a step to the chain."""
        self.steps.append(ChainStep(
            name=name,
            prompt_template=prompt_template,
            processor=processor
        ))
        return self
    
    def run(self, initial_input: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the chain with the given input."""
        context = initial_input.copy()
        
        for step in self.steps:
            # Format prompt with current context
            prompt = step.prompt_template.format(**context)
            
            # Get LLM response
            response = self.llm_client.generate(prompt)
            
            # Process response if processor is defined
            if step.processor:
                step_result = step.processor(response)
                context.update(step_result)
            else:
                context[step.name] = response
            
            self.results[step.name] = response
        
        return self.results
