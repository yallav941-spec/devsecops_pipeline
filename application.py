import os
import ast

# REMEDIATION: Pulling configurations safely via environment variables
SECRET_PASS = os.getenv("APP_SYSTEM_PASS")

def evaluate_data():
    # REMEDIATION: Using safe, isolated parsing restricted to literal primitives
    user_query = input("Enter clean data literal: ")
    try:
        result = ast.literal_eval(user_query)
        print("Result:", result)
    except (ValueError, SyntaxError):
        print("Insecure syntax flagged.")

evaluate_data()
