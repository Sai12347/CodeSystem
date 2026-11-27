def visible():
    return [{'in': {'numCourses': 2, 'prerequisites': [[1, 0]]}}, {'in': {'numCourses': 2, 'prerequisites': [[1, 0], [0, 1]]}}]

def hidden():
    return [{'in': {'numCourses': 1, 'prerequisites': []}}, {'in': {'numCourses': 3, 'prerequisites': [[0, 1], [0, 2], [1, 2]]}}, {'in': {'numCourses': 3, 'prerequisites': [[1, 0], [2, 1], [0, 2]]}}, {'in': {'numCourses': 4, 'prerequisites': [[1, 0], [2, 0], [3, 1], [3, 2]]}}, {'in': {'numCourses': 5, 'prerequisites': [[1, 0], [2, 1], [3, 2], [4, 3]]}}, {'in': {'numCourses': 4, 'prerequisites': [[0, 1], [2, 3], [1, 2], [3, 0]]}}, {'in': {'numCourses': 4, 'prerequisites': [[2, 0], [1, 0], [3, 1], [3, 2], [1, 3]]}}, {'in': {'numCourses': 5, 'prerequisites': []}}, {'in': {'numCourses': 6, 'prerequisites': [[3, 0], [3, 1], [4, 1], [4, 2], [5, 3], [5, 4]]}}, {'in': {'numCourses': 3, 'prerequisites': [[1, 0]]}}]
