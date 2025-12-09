def is_palindrome(text):
    
    cleaned_text = ''.join(char.lower() for char in text if char.isalnum())
    reversed_text = cleaned_text[::-1]
    return cleaned_text == reversed_text
if __name__ == "__main__":
    try:
        input_string = input("Enter a string: ")
        
        if is_palindrome(input_string):
            print(f"The string '{input_string}' is a palindrome.")
        else:
            print(f"The string '{input_string}' is NOT a palindrome.")
            
    except EOFError:
        print("\nInput cancelled.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")