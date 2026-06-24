from utils import count_words, reverse_words, capitalize_words, remove_duplicates, truncate


def test_count_words():
    assert count_words("hello world") == 2
    assert count_words("") == 0
    assert count_words("   ") == 0
    assert count_words("one") == 1


def test_reverse_words():
    assert reverse_words("hello world") == "world hello"
    assert reverse_words("a b c") == "c b a"


def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("python is fun") == "Python Is Fun"


def test_remove_duplicates():
    assert remove_duplicates(["a", "b", "a", "c"]) == ["a", "b", "c"]
    assert remove_duplicates([]) == []
    assert remove_duplicates(["x"]) == ["x"]


def test_truncate():
    assert truncate("hello world", 5) == "he..."
    assert truncate("hi", 10) == "hi"
    assert truncate("hello world", 8, "…") == "hello w…"
