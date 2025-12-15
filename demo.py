import re  # Import the Regular Expressions library

def check_password_strength(password):
    """
    Checks the strength of a password based on 5 criteria:
    1. Length (8+ chars)
    2. Contains lowercase
    3. Contains uppercase
    4. Contains numbers
    5. Contains special characters
    """
    
    score = 0
    feedback = [] # We will store tips to improve the password here

    # Criterion 1: Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("- Password is too short (needs 8+ characters).")
    # Criterion 2: Lowercase Letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("- Missing lowercase letters.")

    # Criterion 3: Uppercase Letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("- Missing uppercase letters.")

    # Criterion 4: Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("- Missing numbers.")

    # Criterion 5: Special Characters
    if re.search(r"[\W_]", password): # \W matches any character that is NOT alphanumeric
        score += 1
    else:
        feedback.append("- Missing special characters (e.g., @, #, $).")

    # --- FINAL VERDICT ---
    print(f"\nPassword Score: {score}/5")
    
    if score == 5:
        print("Rating: STRONG Password! ✅")
    elif score >= 3:
        print("Rating: MEDIUM Password. ⚠️")
    else:
        print("Rating: WEAK Password. ❌")
    
    # Print feedback if the password isn't perfect
    if feedback:
        print("\nSuggestions to improve:")
        for tip in feedback:
            print(tip)

# --- USER INPUT SECTION ---
if __name__ == "__main__":
    print("--- PASSWORD STRENGTH CHECKER ---")
    user_password = input("Enter a password to test: ")
    check_password_strength(user_password)