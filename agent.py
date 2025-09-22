from openai import OpenAI
from agent_core import math_agent
from guardrails import output_guardrail


def sdk_math_function(input_text: str) -> str:
    # Step 1: normal agent ka response (math_agent se)
    try:
        
        raw = math_agent(input_text)
        # Step 2: output guardrail apply
        safe = output_guardrail(raw)
        return safe

    except Exception:
        safe= output_guardrail(input_text)
        if safe != input_text:
            return safe
        else:
            return "sorry, I can handle only math expression."