# Date: 30/03/2026
# Assignment: Prompt Engineer

def simulate_llm(prompt):
    """Simulate LLM outputs based on keyword presence representing weak vs strong prompts."""
    prompt_lower = prompt.lower()
    
    # Resume
    if "resume" in prompt_lower:
        if "professional" in prompt_lower and "metrics" in prompt_lower:
            return "Professional summary highlighting 3 years of ML experience. Increased model accuracy by 15% and reduced inference time by 20%. Organized in clear bullet points tailored for a Data Scientist role."
        else:
            return "Here is a resume: I worked in ML. I like coding. I made models."
            
    # Business idea
    elif "business idea" in prompt_lower:
        if "target audience" in prompt_lower and "revenue model" in prompt_lower:
            return "Business: Eco-Friendly Meal Prep Delivery. Target Audience: Busy health-conscious professionals. Revenue Model: Monthly subscription ($150/mo). USP: Zero-waste packaging."
        else:
            return "You could sell food to people online."
            
    # Study plan
    elif "study plan" in prompt_lower:
        if "schedule" in prompt_lower and "milestones" in prompt_lower:
            return "Week 1-2: Python Basics (2 hrs/day). Milestone: Build calculator.\nWeek 3-4: Data Science Libs (Pandas/NumPy). Milestone: Analyze CSV.\nWeek 5-6: Intro to ML (Scikit-Learn). Milestone: Train a classifier."
        else:
            return "You should study Python every day and then learn machine learning."
            
    return "I don't understand the prompt."

def main():
    print("--- Prompt Engineer ---\n")
    
    tasks = [
        {
            "task": "Resume Generation",
            "weak": "Write a resume for an ML engineer.",
            "strong": "Act as an expert career coach. Write a professional resume for an ML engineer with 3 years of experience. Include specific metrics, action verbs, and format it clearly for a Data Scientist application."
        },
        {
            "task": "Business Idea",
            "weak": "Give me a business idea.",
            "strong": "Propose a unique, sustainable e-commerce business idea. Include the target audience, a clear revenue model, and a unique selling proposition (USP)."
        },
        {
            "task": "Study Plan",
            "weak": "Make a plan to learn Python and ML.",
            "strong": "Create a structured 6-week study plan to learn Python and Machine Learning. Break it down by weeks, include a daily schedule (2 hrs/day), and define specific milestones for every phase."
        }
    ]
    
    print("Input:")
    for t in tasks:
        print(f"Task: {t['task']}")
    print()
    
    print("Processed Data:")
    print("Generating simulated responses for both weak and strong prompts...\n")
    
    print("Result:")
    for t in tasks:
        print(f"--- {t['task']} ---")
        print(f"Weak Prompt: {t['weak']}")
        print(f"Output: {simulate_llm(t['weak'])}\n")
        
        print(f"Strong Prompt: {t['strong']}")
        print(f"Output: {simulate_llm(t['strong'])}\n")
        
    print("Explanation:")
    print("Strong prompts provide context, specify constraints (e.g., target audience, schedule), define the role ('Act as an expert'), and clearly state the desired output format. This drastically improves the quality and usefulness of AI-generated responses.")

if __name__ == "__main__":
    main()
