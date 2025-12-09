def process_sentence(sentence):
    words = sentence.split()
    word_count = len(words)   
    reversed_words = words[::-1]
    reversed_sentence = " ".join(reversed_words)
    modified_sentence = "-".join(words)

    print(f"Number of words: {word_count}")
    print(f"Reversed sentence: {reversed_sentence}")
    print(f"Modified sentence: {modified_sentence}")

if __name__ == "__main__":
    try:
        input_sentence = input("Enter a sentence: ")
        if not input_sentence.strip():
            print("Error: Input cannot be empty.")
        else:
            process_sentence(input_sentence)
            
    except EOFError:
        print("\nInput cancelled.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")