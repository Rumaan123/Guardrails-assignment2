def math_agent(input_text:str) -> str:
    try:
        return(eval(input_text))
    
    except:
        return "sorry, I can handle only math expression"
