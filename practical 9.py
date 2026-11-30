
# STRIPS Planning for Blocks World

# Initial state
initial_state = {
    "ON(A, TABLE)",
    "ON(B, TABLE)",
    "CLEAR(A)",
    "CLEAR(B)",
    "ARMEMPTY"
}

# Goal state
goal_state = {
    "ON(A, B)"
}

# STRIPS action: Pick up a block
def pickup(x):
    return {
        "pre": {f"ON({x}, TABLE)", f"CLEAR({x})", "ARMEMPTY"},
        "add": {f"HOLDING({x})"},
        "delete": {f"ON({x}, TABLE)", f"CLEAR({x})", "ARMEMPTY"}
    }

# STRIPS action: Stack one block on another
def stack(x, y):
    return {
        "pre": {f"HOLDING({x})", f"CLEAR({y})"},
        "add": {f"ON({x}, {y})", f"CLEAR({x})", "ARMEMPTY"},
        "delete": {f"HOLDING({x})", f"CLEAR({y})"}
    }

# Apply action if preconditions are satisfied
def apply_action(state, action):
    if action["pre"].issubset(state):
        return (state - action["delete"]) | action["add"]
    return None

# Generate plan
def planning():
    state = initial_state.copy()
    plan = []

    # Pick up block A
    action = pickup("A")
    state = apply_action(state, action)

    if state is None:
        return None

    plan.append("PICKUP(A)")

    # Stack A on block B
    action = stack("A", "B")
    state = apply_action(state, action)

    if state is None:
        return None

    plan.append("STACK(A, B)")

    # Check whether goal is achieved
    if goal_state.issubset(state):
        return plan

    return None


print("Initial State:")
print(initial_state)

print("\nGoal State:")
print(goal_state)

plan = planning()

print("\nPlanning Steps:")
if plan:
    for step in plan:
        print(step)

    print("\nGoal Achieved Successfully!")
else:
    print("Goal cannot be achieved.")
