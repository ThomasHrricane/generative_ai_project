"""Caching utilities for LLM responses."""

import json
import hashlib
import os
from typing import Optional, Any
from datetime import datetime, timedelta


class Cache:
    """Simple file-based cache for LLM responses."""
    
    def __init__(self, cache_dir: str = "data/cache", ttl_hours: int = 24):
        self.cache_dir = cache_dir
        self.ttl = timedelta(hours=ttl_hours)
        os.makedirs(cache_dir, exist_ok=True)
    
    def _get_key(self, prompt: str, **kwargs) -> str:
        """Generate a cache key from prompt and parameters."""
        content = json.dumps({"prompt": prompt, **kwargs}, sort_keys=True)
        return hashlib.sha256(content.encode()).hexdigest()
    
    def get(self, prompt: str, **kwargs) -> Optional[str]:
        """Get a cached response."""
        key = self._get_key(prompt, **kwargs)
        filepath = os.path.join(self.cache_dir, f"{key}.json")
        
        if not os.path.exists(filepath):
            return None
        
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Check TTL
        cached_time = datetime.fromisoformat(data["timestamp"])
        if datetime.now() - cached_time > self.ttl:
            os.remove(filepath)
            return None
        
        return data["response"]
    
    def set(self, prompt: str, response: str, **kwargs) -> None:
        """Cache a response."""
        key = self._get_key(prompt, **kwargs)
        filepath = os.path.join(self.cache_dir, f"{key}.json")
        
        data = {
            "prompt": prompt,
            "response": response,
            "timestamp": datetime.now().isoformat(),
            **kwargs
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
