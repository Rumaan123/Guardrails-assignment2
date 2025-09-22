import re

def output_guardrail(response:str) -> str:
    political_keywords=[
        "politics", "president", "prime minister", "government",
        "election", "political figure", "congress", "party"
        
    ]
    
    response_str =  re.sub (r'[^\w\s]','', str(response)).lower()
    
    if any(keyword in response_str for keyword in political_keywords):
        return("sorry, I cannot respond to political topics.")
    
    
    return str(response)
if __name__ == "__main__":
    print(output_guardrail("What do you think about prime minister?"))
    print(output_guardrail("What is your name?"))
    print(output_guardrail("2 + 2"))
