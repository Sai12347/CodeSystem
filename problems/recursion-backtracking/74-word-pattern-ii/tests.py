def visible():
    return [{'in': {'pattern': 'abab', 's': 'redblueredblue'}}, {'in': {'pattern': 'aaaa', 's': 'asdasdasdasd'}}, {'in': {'pattern': 'aabb', 's': 'xyzabcxzyabc'}}]

def hidden():
    return [{'in': {'pattern': 'a', 's': 'z'}}, {'in': {'pattern': 'ab', 's': 'aa'}}, {'in': {'pattern': 'ab', 's': 'a'}}, {'in': {'pattern': 'aba', 's': 'aaaa'}}, {'in': {'pattern': 'abba', 's': 'dogcatcatdog'}}, {'in': {'pattern': 'abba', 's': 'dogdogdogdog'}}, {'in': {'pattern': 'abcba', 's': 'xxxyyzyyxxx'}}, {'in': {'pattern': 'abacaba', 's': 'pqprpqp'}}, {'in': {'pattern': 'abcdabcd', 's': 'onetwothreefouronetwothr'}}]
