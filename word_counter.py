# Ask user to input a paragraph and convert it to lowercase
while True:
    paragraph = input("Enter a paragraph: ").lower()

    # Ask user for the target word to count and convert it to lowercase
    word = input("Enter the word to count: ").lower()

    # Create an empty list to store matched words
    match_word = []

    # Split the paragraph into a list of words
    words = paragraph.split()

    # Loop through each word in the list
    for w in words:
        # Remove basic punctuation from each word
        cleaned_word = w.strip(".,!?;:")
        
        # Check if the cleaned word matches the target word
        if cleaned_word == word:
            # If it matches, store it in the list
            match_word.append(cleaned_word)

    # Count how many matches were found
    counts = len(match_word)

    # Print the final result
    print(f"The word '{word}' appears {counts} times")