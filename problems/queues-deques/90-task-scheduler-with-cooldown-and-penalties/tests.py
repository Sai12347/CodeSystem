def visible():
    return [{'in': {'tasks': [1, 2, 1, 2, 3, 1], 'cooldown': 3}}, {'in': {'tasks': [5, 8, 8, 5], 'cooldown': 2}}]

def hidden():
    return [{'in': {'tasks': [1], 'cooldown': 5}}, {'in': {'tasks': [1, 1], 'cooldown': 2}}, {'in': {'tasks': [1, 2, 3], 'cooldown': 5}}, {'in': {'tasks': [1, 1, 1], 'cooldown': 0}}, {'in': {'tasks': [1, 1, 1], 'cooldown': 3}}, {'in': {'tasks': [4, 4, 4, 4], 'cooldown': 1}}, {'in': {'tasks': [10, 20, 10, 20], 'cooldown': 2}}, {'in': {'tasks': [1, 2, 3, 1, 2, 3], 'cooldown': 2}}, {'in': {'tasks': [1, 2, 3, 1, 2, 3], 'cooldown': 3}}, {'in': {'tasks': [100, 200, 300, 400], 'cooldown': 10}}]
