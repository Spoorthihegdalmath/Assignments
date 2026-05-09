# Date: 20-03-2026
# Assignment Name: Text Challenges

import re

def NLP_regex_challenges():
    """
    Solves various text parsing challenges using Python's Regular Expressions.
    """
    print("--- Text Processing Challenges ---")
    
    # Simulated Raw Data
    raw_document = """
    Contact us at support@suprmentr.com or admin@domain.co.uk for inquiries.
    Call our global line: +1-800-555-0199 or local branch: 987-654-3210.
    Invoices: #INV-4921, #INV-9201.
    """
    
    # Step 1: Extract all Email Addresses using Regex
    print("\n[Challenge 1: Extract Emails]")
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, raw_document)
    print(f"Found Emails: {emails}")
    
    # Step 2: Extract Phone Numbers
    print("\n[Challenge 2: Extract Phone Numbers]")
    phone_pattern = r'\+?\d{1,3}?[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    phones = re.findall(phone_pattern, raw_document)
    print(f"Found Phones: {phones}")
    
    # Step 3: Extract Invoice IDs
    print("\n[Challenge 3: Extract Invoice IDs]")
    invoice_pattern = r'#INV-\d{4}'
    invoices = re.findall(invoice_pattern, raw_document)
    print(f"Found Invoices: {invoices}")
    
    # Step 4: Clean extra whitespaces in string
    print("\n[Challenge 4: Text Cleaning]")
    messy_string = "   This    is a     very messy text   with   weird formatting.   "
    clean_string = re.sub(r'\s+', ' ', messy_string).strip()
    print(f"Original: '{messy_string}'")
    print(f"Cleaned : '{clean_string}'")

if __name__ == "__main__":
    NLP_regex_challenges()
