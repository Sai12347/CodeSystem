def visible():
    return [{'in': {'start': [0, 0, 0], 'target': [0, 0, 2], 'forbidden': [[0, 0, 1]]}}, {'in': {'start': [0, 0, 0], 'target': [1, 1, 1], 'forbidden': []}}]

def hidden():
    return [{'in': {'start': [1, 2, 3], 'target': [1, 2, 3], 'forbidden': []}}, {'in': {'start': [0, 0, 0], 'target': [0, 0, 0], 'forbidden': [[0, 0, 0]]}}, {'in': {'start': [0, 0, 0], 'target': [9, 9, 9], 'forbidden': []}}, {'in': {'start': [5, 5, 5], 'target': [4, 5, 6], 'forbidden': [[4, 5, 5], [5, 5, 6]]}}, {'in': {'start': [1, 2, 3], 'target': [3, 2, 1], 'forbidden': [[2, 2, 2]]}}, {'in': {'start': [0, 0, 0], 'target': [5, 5, 5], 'forbidden': []}}, {'in': {'start': [0, 0, 0], 'target': [0, 5, 0], 'forbidden': [[0, 1, 0], [0, 9, 0]]}}, {'in': {'start': [1, 1, 1], 'target': [2, 2, 2], 'forbidden': []}}, {'in': {'start': [9, 0, 1], 'target': [1, 0, 9], 'forbidden': []}}, {'in': {'start': [0, 0, 0], 'target': [1, 0, 0], 'forbidden': [[1, 0, 0]]}}]
