import secrets
import string

def generate_password(length, caps, symbols):
    """Generate password with exact count of uppercase and symbols."""
    
    if caps + symbols > length:
        raise ValueError(f"Caps ({caps}) + symbols ({symbols}) exceeds length ({length})")
    
    password = []
    
    # Add exact number of uppercase letters
    for _ in range(caps):
        password.append(secrets.choice(string.ascii_uppercase))
    
    # Add exact number of symbols
    for _ in range(symbols):
        password.append(secrets.choice(string.punctuation))
    
    # Fill rest with lowercase
    remaining = length - caps - symbols
    for _ in range(remaining):
        password.append(secrets.choice(string.ascii_lowercase))
    
    # Shuffle so positions aren't predictable
    secrets.SystemRandom().shuffle(password)
    
    return ''.join(password)


def get_number(prompt, min_val=0):
    """Get valid number from user input."""
    while True:
        try:
            value = int(input(prompt))
            if value < min_val:
                print(f"Please enter a number >= {min_val}")
                continue
            return value
        except ValueError:
            print("Please enter a valid number")


def main():
    print("Password Generator")
    print("-" * 20)
    
    # Get inputs from user
    length = get_number("Total password length: ", min_val=1)
    caps = get_number("How many uppercase letters: ", min_val=0)
    symbols = get_number("How many symbols: ", min_val=0)
    
    # Validate
    if caps + symbols > length:
        print(f"\nError: {caps} caps + {symbols} symbols = {caps + symbols}, but length is only {length}")
        print("Please try again.")
        return
    
    # Generate and show
    password = generate_password(length, caps, symbols)
    
    print("\n" + "-" * 20)
    print(f"Your password: {password}")
    print("-" * 20)


if __name__ == "__main__":
    main()
