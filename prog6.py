import sys

if len(sys.argv) != 2:
    print("Usage: python palindrome.py <string>")
    sys.exit(1)
else:
    text = sys.argv[1]

    text_lower = text.lower()

    reversed_text = text_lower[::-1]

    if text_lower == reversed_text:
        print(f"{text} is a palindrome.")
    else:
        print(f"{text} is not a palindrome.")
