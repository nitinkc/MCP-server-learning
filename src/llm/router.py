
from src.tools.calculator import add

# LLM-compatible routing scaffold

def route(prompt: str):
    if 'add' in prompt:
        return add, {'a': 2, 'b': 3}
    return None, {}
