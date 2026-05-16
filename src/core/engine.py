
from src.llm.router import route
from src.memory.store import MemoryStore
from src.observability.tracer import trace

memory = MemoryStore()

def handle_prompt(prompt: str):
    trace('prompt_received', {'prompt': prompt})

    tool, args = route(prompt)

    if tool:
        result = tool(**args)
        memory.save(prompt, result)
        trace('tool_executed', {'tool': tool.__name__, 'result': result})
        return result

    return "No suitable tool found"
