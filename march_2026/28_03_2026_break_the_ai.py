# Date: 28/03/2026
# Assignment: Break the AI

def simulate_ai_response(prompt):
    """A simplistic rule-based AI simulation that fails on tricky prompts."""
    prompt_lower = prompt.lower()
    
    if "tall" in prompt_lower and "short" in prompt_lower:
        return "The person is tall and short.", "AI gets confused by contradictory statements and takes them literally."
    elif "it" in prompt_lower and not any(noun in prompt_lower for noun in ["dog", "cat", "car"]):
        return "I do not understand what 'it' refers to.", "AI struggles with missing or ambiguous context (pronoun resolution)."
    elif "if" in prompt_lower and "then" not in prompt_lower:
        return "...Waiting for more input...", "AI fails to handle an incomplete logical sequence."
    elif "both" in prompt_lower and "neither" in prompt_lower:
        return "Yes, both and neither are true.", "AI agrees with contradictory conditions without logical validation."
    elif "is not not" in prompt_lower:
        return "I am unable to process double negatives properly.", "AI parsing logic breaks on convoluted grammar."
    else:
        return "I can help with that.", "Standard response."

def main():
    print("--- Break the AI ---\n")
    
    # List of tricky prompts
    prompts = [
        "John is very tall, but he is also incredibly short.",
        "When you put it there, does it fit?",
        "If I decide to go to the store and",
        "It is both raining and neither raining nor sunny.",
        "The answer is not not incorrect."
    ]
    
    print("Input:")
    for p in prompts:
        print(f"- '{p}'")
    print()
    
    print("Processed Data:")
    print("Sending tricky prompts to the simulated AI...\n")
    
    print("Result:")
    for prompt in prompts:
        response, observation = simulate_ai_response(prompt)
        print(f"Prompt: {prompt}")
        print(f"AI Response: {response}")
        print(f"Observation: {observation}\n")
        
    print("Explanation:")
    print("Current AI models (especially simplistic or rule-based ones) can easily break when faced with contradictions, missing references, incomplete thoughts, or tricky grammar. Robust LLMs handle this better, but still suffer from vulnerabilities.")

if __name__ == "__main__":
    main()
