def visible():
    return [{'in': {'characters': 'abc', 'combLength': 2, 'k': 2}}, {'in': {'characters': 'abcd', 'combLength': 3, 'k': 4}}, {'in': {'characters': 'abcdef', 'combLength': 1, 'k': 1}}]

def hidden():
    return [{'in': {'characters': 'z', 'combLength': 1, 'k': 1}}, {'in': {'characters': 'abcde', 'combLength': 5, 'k': 1}}, {'in': {'characters': 'abcde', 'combLength': 3, 'k': 1}}, {'in': {'characters': 'abcde', 'combLength': 3, 'k': 10}}, {'in': {'characters': 'abcdefgh', 'combLength': 4, 'k': 35}}, {'in': {'characters': 'abcdefghij', 'combLength': 5, 'k': 252}}, {'in': {'characters': 'abcdefghijklmno', 'combLength': 6, 'k': 3210}}, {'in': {'characters': 'abcdefghijklmnopqrst', 'combLength': 8, 'k': 50000}}, {'in': {'characters': 'abcdefghijklmnopqrstuvwxyz', 'combLength': 10, 'k': 123456}}]
