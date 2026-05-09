# Date: 28-02-2026
# Assignment Name: Storytelling With Graphs

import os
import random
import matplotlib.pyplot as plt

def generate_sales_dashboard():
    """
    Generates a mock sales dashboard graph to tell a story through visualization.
    """
    print("--- Storytelling With Graphs ---")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Step 1: Mock data generation for Sales over 6 months
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    revenue = [random.randint(10000, 50000) for _ in range(6)]
    profit_margins = [random.uniform(0.1, 0.4) for _ in range(6)]
    profit = [rev * margin for rev, margin in zip(revenue, profit_margins)]
    
    # Step 2: Initialize figure logic
    plt.figure(figsize=(10, 6))
    
    # Creating a line chart for Revenue
    plt.plot(months, revenue, marker='o', color='b', label='Total Revenue ($)', linewidth=2)
    # Creating a bar chart for Profit behind the line pattern
    plt.bar(months, profit, color='orange', alpha=0.6, label='Net Profit ($)')
    
    # Step 3: Annotate and format
    plt.title("H1 2026 Financial Overview Dashboard", fontsize=16, fontweight='bold')
    plt.xlabel("Months", fontsize=12)
    plt.ylabel("Amount in USD", fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.legend()
    
    # Step 4: Write output dynamically to root 'Assignments' path
    dashboard_path = os.path.join(script_dir, "..", "sales_dashboard.png")
    
    print(f"Saving generated dashboard image to: {dashboard_path}")
    plt.tight_layout()
    plt.savefig(dashboard_path, dpi=300)
    plt.close()
    print("Dashboard generated and saved successfully!")

if __name__ == "__main__":
    generate_sales_dashboard()
