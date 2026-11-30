
# Value Iteration in Grid World

rows = 3
cols = 3

# Define rewards
rewards = {
    (2, 2): 10,
    (1, 1): -5
}

gamma = 0.9
theta = 0.001

actions = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}

# Initialize state values
V = {(r, c): 0 for r in range(rows) for c in range(cols)}

goal = (2, 2)
obstacle = (1, 1)

# Check next state
def get_next_state(state, action):
    r, c = state
    dr, dc = actions[action]

    nr, nc = r + dr, c + dc

    if (nr < 0 or nr >= rows or
        nc < 0 or nc >= cols or
        (nr, nc) == obstacle):
        return state

    return (nr, nc)


# Perform value iteration
while True:
    delta = 0
    new_V = V.copy()

    for state in V:
        if state == goal or state == obstacle:
            continue

        values = []

        for action in actions:
            next_state = get_next_state(state, action)
            reward = rewards.get(next_state, -1)

            value = reward + gamma * V[next_state]
            values.append(value)

        new_V[state] = max(values)
        delta = max(delta, abs(new_V[state] - V[state]))

    V = new_V

    if delta < theta:
        break


# Display state values
print("VALUE ITERATION RESULTS:")

for r in range(rows):
    for c in range(cols):
        print(round(V[(r, c)], 2), end="\t")
    print()


# Generate optimal policy
print("\nOPTIMAL POLICY:")

for r in range(rows):
    for c in range(cols):
        state = (r, c)

        if state == goal:
            print("G", end="\t")
        elif state == obstacle:
            print("X", end="\t")
        else:
            best_action = max(
                actions,
                key=lambda a: (
                    rewards.get(get_next_state(state, a), -1)
                    + gamma * V[get_next_state(state, a)]
                )
            )
            print(best_action, end="\t")
    print()
