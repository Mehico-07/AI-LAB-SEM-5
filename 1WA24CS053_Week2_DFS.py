START = (1, 2, 3, 4, 0, 6, 7, 5, 8)
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVES = [('Up', -3), ('Down', 3), ('Left', -1), ('Right', 1)]


def get_neighbours(state):
    result = []
    b = state.index(0)
    for name, move in MOVES:
        n = b + move
        if name == 'Up' and b < 3:
            continue
        if name == 'Down' and b > 5:
            continue
        if name == 'Left' and b % 3 == 0:
            continue
        if name == 'Right' and b % 3 == 2:
            continue
        s = list(state)
        s[b], s[n] = s[n], s[b]
        result.append((tuple(s), name))
    return result


def show_state(state):
    for i in range(0, 9, 3):
        print(state[i:i + 3])
    print()


def dfs(start, goal):
    stack = [(start, [])]
    visited = set()
    while stack:
        state, path = stack.pop()
        if state == goal:
            return path
        if state in visited:
            continue
        visited.add(state)
        for new_state, move in reversed(get_neighbours(state)):
            if new_state not in visited:
                stack.append((new_state, path + [(new_state, move)]))
    return None


path = dfs(START, GOAL)
print("Initial State:")
show_state(START)
print("Goal State:")
show_state(GOAL)
if path is None:
    print("No solution found")
else:
    print("Solution found")
    print("Number of moves:", len(path))
    for state, move in path:
        print("Move:", move)
        show_state(state)
