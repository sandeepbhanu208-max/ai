
import heapq

goal = "123456780"

# HEURISTIC 1: Misplaced Tile
def misplaced(state):
    h = 0

    # Count tiles in incorrect positions
    for i in range(9):
        if state[i] != '0' and state[i] != goal[i]:
            h += 1

    return h


# HEURISTIC 2: Manhattan Distance
def manhattan(state):
    h = 0

    # Calculate distance of each tile from goal position
    for i in range(9):
        if state[i] != '0':
            tile = int(state[i]) - 1
            h += abs(i // 3 - tile // 3)
            h += abs(i % 3 - tile % 3)

    return h


# A* SEARCH ALGORITHM
def astar(start, heuristic):
    pq = [(heuristic(start), 0, start)]
    visited = {}
    expanded = 0

    while pq:
        f, g, state = heapq.heappop(pq)

        if state in visited and visited[state] <= g:
            continue

        visited[state] = g
        expanded += 1

        # Check whether goal is reached
        if state == goal:
            print("Solution Found!")
            print("Path Cost:", g)
            print("Nodes Expanded:", expanded)
            return

        zero = state.index('0')
        x, y = zero // 3, zero % 3

        # Generate possible moves
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < 3 and 0 <= ny < 3:
                new_pos = nx * 3 + ny
                temp = list(state)
                temp[zero], temp[new_pos] = temp[new_pos], temp[zero]
                new_state = ''.join(temp)

                new_g = g + 1

                if new_state not in visited or new_g < visited[new_state]:
                    h = heuristic(new_state)
                    f = new_g + h

                    heapq.heappush(pq, (f, new_g, new_state))


# Initial puzzle state
start = "123456708"

print("A* WITH MISPLACED TILE HEURISTIC")
astar(start, misplaced)

print("\nA* WITH MANHATTAN DISTANCE HEURISTIC")
astar(start, manhattan)
