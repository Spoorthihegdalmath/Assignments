# Date: 09-02-2026
# Assignment Name: AI Around Me

def display_ai_applications():
    """
    Simulates a small info hub showing common AI applications in daily life.
    """
    # Step 1: Define a dictionary of domains and AI applications
    ai_domains = {
        "Healthcare": "Medical imaging analysis, disease prediction, virtual nursing.",
        "Finance": "Algorithmic trading, fraud detection, automated customer service.",
        "Entertainment": "Content recommendations (Netflix, Spotify), AI-generated art.",
        "Transportation": "Self-driving cars, traffic management, route optimization.",
        "Smart Home": "Voice assistants (Alexa, Siri), smart thermostats."
    }
    
    # Step 2: Iterate over domains and display them
    print("=== AI Around Me ===")
    print("How artificial intelligence impacts our daily lives across various domains:\n")
    
    for domain, description in ai_domains.items():
        print(f"[*] {domain}:")
        print(f"    -> {description}")
    
    # Step 3: Interactive mock feature
    print("\n-------------------------")
    print("Note: AI is continually evolving. Explore more around you!")

# Step 4: Execute the function
if __name__ == "__main__":
    display_ai_applications()
