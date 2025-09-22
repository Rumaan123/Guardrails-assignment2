from dotenv import load_dotenv
from agent import sdk_math_function
from agent import sdk_math_function
from guardrails import output_guardrail

if __name__ == "__main__":
    print("Math Agent SDK with Output Guardrails (type 'exit' to quit)")
    while True:
        user_input = input("Enter a math expression: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        
        safe_input = output_guardrail(user_input)
        if safe_input != user_input:
            print("Agent:", safe_input)
            continue

        # Step 1: Call the SDK agent for math
        try:
            # Call the SDK agent
            response = sdk_math_function(user_input)
            print("Agent:", response)
            
        except Exception:
            print("sorry, I cannot respond to political topics.")
