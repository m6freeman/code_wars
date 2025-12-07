# Return the number (count) of vowels in the given string.

# We will consider a, e, i, o, u as vowels for this Kata (but not y).

# The input string will only consist of lower case letters and/or spaces.


def solution(sentence: str) -> int:
    return len([x for x in sentence if x in ["a", "e", "i", "o", "u"]])


if __name__ == "__main__":
    assert solution("aeiou") == 5
    assert solution("y") == 0
    assert solution("bcdfghjklmnpqrstvwxz y") == 0
    assert solution("") == 0
    assert solution("abracadabra") == 5
