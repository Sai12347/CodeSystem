def visible():
    return [{'in': {'n': 3, 'relations': [[1, 3], [2, 3]]}}, {'in': {'n': 3, 'relations': [[1, 2], [2, 3], [3, 1]]}}]

def hidden():
    return [{'in': {'n': 1, 'relations': []}}, {'in': {'n': 2, 'relations': [[1, 2]]}}, {'in': {'n': 4, 'relations': [[1, 2], [2, 3], [3, 4]]}}, {'in': {'n': 4, 'relations': [[1, 4], [2, 4], [3, 4]]}}, {'in': {'n': 4, 'relations': [[1, 2], [3, 4]]}}, {'in': {'n': 4, 'relations': [[1, 2], [2, 3], [3, 1], [4, 1]]}}, {'in': {'n': 5, 'relations': [[1, 2], [2, 3], [3, 4], [4, 5]]}}, {'in': {'n': 5, 'relations': [[1, 5], [2, 5], [3, 5], [4, 5]]}}, {'in': {'n': 3, 'relations': [[1, 2]]}}, {'in': {'n': 5, 'relations': [[2, 1], [3, 2], [4, 3], [5, 4]]}}]
