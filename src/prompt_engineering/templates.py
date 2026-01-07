"""Prompt template management."""

import os
import yaml
from typing import Dict, Any, Optional
from string import Template


class PromptTemplate:
    """A reusable prompt template with variable substitution."""
    
    def __init__(self, template: str, name: str = "unnamed"):
        self.template = template
        self.name = name
        self._template_obj = Template(template)
    
    def format(self, **kwargs) -> str:
        """Format the template with the given variables."""
        return self._template_obj.safe_substitute(**kwargs)
    
    @classmethod
    def from_file(cls, filepath: str) -> "PromptTemplate":
        """Load a template from a file."""
        with open(filepath, 'r') as f:
            content = f.read()
        name = os.path.splitext(os.path.basename(filepath))[0]
        return cls(template=content, name=name)
    
    def __repr__(self) -> str:
        return f"PromptTemplate(name='{self.name}')"


def load_template(template_dir: str, template_name: str) -> PromptTemplate:
    """Load a template by name from a directory."""
    filepath = os.path.join(template_dir, f"{template_name}.txt")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Template not found: {filepath}")
    return PromptTemplate.from_file(filepath)
