# Date: 19-03-2026
# Assignment Name: Mini Project Proposal

def generate_proposal():
    """
    Auto-generates a formatted proposal document based on parameters.
    """
    print("--- Mini Project Proposal Generator ---")
    
    # Step 1: Define Project Details
    project_metadata = {
        "title": "Intelligent Customer Retention Pipeline",
        "author": "Intern",
        "date": "March 2026",
        "objective": "To build an end-to-end Machine Learning pipeline capable of predicting customer churn and outputting actionable insights for the marketing team.",
        "technologies": ["Python", "Pandas", "Scikit-Learn", "Matplotlib"],
        "dataset": "Internal CRM dataset + Public Kaggle demographics (mall_customers.csv format)."
    }
    
    # Step 2: Format the Output Document
    proposal_text = f"""
    ==================================================
                 MINI PROJECT PROPOSAL
    ==================================================
    
    Project Title : {project_metadata['title']}
    Author        : {project_metadata['author']}
    Date          : {project_metadata['date']}
    
    1. OBJECTIVE
    ------------
    {project_metadata['objective']}
    
    2. DATASET DEPENDENCIES
    -----------------------
    {project_metadata['dataset']}
    
    3. TECH STACK
    -------------
    """
    
    # Step 3: Compile technologies
    for tech in project_metadata['technologies']:
        proposal_text += f"- {tech}\n    "
        
    proposal_text += """
    4. ANTICIPATED OUTCOMES
    -----------------------
    A deployment-ready classification model with > 85% accuracy and an interactive insights dashboard.
    
    ==================================================
    Status: APPROVED for Implementation.
    """
    
    # Step 4: Display Output
    print("Generating comprehensive proposal...\n")
    print(proposal_text)

if __name__ == "__main__":
    generate_proposal()
