# text-utils

Simple Python text utility functions.

## Functions

- `count_words(text)` — counts the number of words in a string
- `reverse_words(text)` — reverses the order of words
- `capitalize_words(text)` — capitalizes the first letter of each word
- `remove_duplicates(words)` — removes duplicate words from a list while preserving order
- `truncate(text, max_length, suffix="...")` — truncates text to a maximum length

## Usage

```python
from utils import count_words, reverse_words

count_words("hello world")   # 2
reverse_words("a b c")       # "c b a"
```

## Running Tests

```
python -m pytest test_utils.py
```
