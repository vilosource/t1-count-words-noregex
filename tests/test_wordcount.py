import pytest

import wordcount


def test_count_words():
    assert wordcount.count_words("hello world") == 2
    assert wordcount.count_words("one two three four") == 4
    assert wordcount.count_words("single") == 1


def test_empty_string():
    assert wordcount.count_words("") == 0


def test_consecutive_whitespace():
    assert wordcount.count_words("  a  b  ") == 2
    assert wordcount.count_words("   ") == 0
    assert wordcount.count_words("  hello  world  ") == 2


def test_tabs_and_newlines():
    assert wordcount.count_words("tab\there\nand newline") == 4
    assert wordcount.count_words("a\tb\nc\td") == 4
    assert wordcount.count_words("\n\t\n") == 0


def test_mixed_whitespace():
    assert wordcount.count_words("a b\tc\nd") == 4
    assert wordcount.count_words("  \t\nword  \n\t") == 1