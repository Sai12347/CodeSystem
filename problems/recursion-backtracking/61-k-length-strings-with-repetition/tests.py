def visible():
    return [{'in': {'chars': 'ab', 'k': 2}}, {'in': {'chars': 'abc', 'k': 0}}, {'in': {'chars': 'z', 'k': 3}}]

def hidden():
    return [{'in': {'chars': 'a', 'k': 1}}, {'in': {'chars': 'a', 'k': 8}}, {'in': {'chars': 'abc', 'k': 1}}, {'in': {'chars': 'ab', 'k': 3}}, {'in': {'chars': 'abc', 'k': 3}}, {'in': {'chars': 'abcd', 'k': 3}}, {'in': {'chars': 'abcdef', 'k': 2}}, {'in': {'chars': 'ab', 'k': 8}}, {'in': {'chars': 'abcdefghijklmnop', 'k': 2}}]
