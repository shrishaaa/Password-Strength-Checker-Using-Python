
import re
import math

# Function to calculate password entropy
def calculate_entropy(password):
    pool_size = 0
    if re.search(r'[a-z]', password):
        pool_size += 26
    if re.search(r'[A-Z]', password):
        pool_size += 26
    if re.search(r'\d', password):
        pool_size += 10
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        pool_size += 32

    if pool_size == 0:
        return 0  
    entropy = len(password) * math.log2(pool_size)
    return entropy

# Function to check regex rules
def regex_rules(password):
    special_chars = r'[!@#$%^&*(),.?":{}|<>]'
    rules = {
        "length >= 8": len(password) >= 8,
        "lowercase": bool(re.search(r'[a-z]', password)),
        "uppercase": bool(re.search(r'[A-Z]', password)),
        "digit": bool(re.search(r'\d', password)),
        "special character": bool(re.search(special_chars, password))
    }
    return rules

# Function to evaluate password strength
def evaluate_password(password):
    entropy = calculate_entropy(password)
    rules = regex_rules(password)

    print(f"\nPassword: {password}")
    print(f"Entropy: {entropy:.2f} bits")
    print("Regex Checks:")
    for rule, passed in rules.items():
        print(f" - {rule}: {'Passed' if passed else 'Failed'}")

    # Overall strength evaluation
    if entropy < 28 or not all(rules.values()):
        strength = "Weak"
    elif entropy < 36:
        strength = "Moderate"
    else:
        strength = "Strong"

    print(f"Overall Strength: {strength}")

# Main program
if __name__ == "__main__":
    password = input("Enter a password to evaluate: ")
    evaluate_password(password)
    input("\nPress Enter to exit...")
