# Simple password strength checker using string methods

password = input("Enter a password: ")

has_upper = any(ch.isupper() for ch in password)
has_lower = any(ch.islower() for ch in password)
has_digit = any(ch.isdigit() for ch in password)
long_enough = len(password) >= 8

if has_upper and has_lower and has_digit and long_enough:
    print("Strong password!")
else:
    print("Weak password. Tips:")
    if not long_enough:
        print("- Use at least 8 characters")
    if not has_upper:
        print("- Add an uppercase letter")
    if not has_lower:
        print("- Add a lowercase letter")
    if not has_digit:
        print("- Add a number")