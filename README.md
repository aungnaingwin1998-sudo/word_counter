# Word Counter (Python)

## Overview

This is a simple Python program that counts how many times a specific word appears in a paragraph.

The program takes user input, processes the text, and returns the total occurrences of the target word.

---

## Features

* Case-insensitive word matching
* Handles basic punctuation (., ! ? ; :)
* Uses loops and lists for counting logic
* Interactive command-line input

---

## How It Works

1. User enters a paragraph
2. User enters a target word
3. The paragraph is split into individual words
4. Each word is cleaned and compared
5. Matching words are stored in a list
6. The total count is calculated using `len()`

---

## Example

**Input:**

```
Enter a paragraph: hello world hello
Enter the word to count: hello
```

**Output:**

```
The word 'hello' appears 2 times
```

---

## How to Run

Make sure Python is installed, then run:

```
python word_counter.py
```

---

## File Structure

```
word_counter/
 └── word_counter.py
```

---

## Learning Purpose

This project was built as part of my Python learning practice to strengthen my understanding of loops, string manipulation, and basic data handling.

---

## Future Improvements

* Handle more complex punctuation
* Count all words (word frequency dictionary)
* Add file input support (.txt files)
* Build a simple GUI or web version

---

## Author

Aung Naing Win
