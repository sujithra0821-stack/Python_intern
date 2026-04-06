def count_words(filename):
    word_count = {}

    # Open file
    with open(filename, "r") as file:
        text = file.read().lower()

    # Split into words
    words = text.split()

    # Count words
    for word in words:
        word = word.strip(".,!?;:\"()[]{}")

        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    # Print in alphabetical order
    for word in sorted(word_count):
        print(word, ":", word_count[word])


# Get file name from user
file_name = input("Enter file name: ")
count_words(file_name)