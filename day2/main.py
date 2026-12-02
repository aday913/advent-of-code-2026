# Read data
orders = []
with open('test_data', 'r') as f:
    for row in f:
        orders.append(row.strip())

def get_distance(order: str) -> int:
    """
    Given a string list of orders (roygbv), returns total distance traveled (int)
    """
    mapping = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
    }
    position_val = 1  # Always start at red

    distance_traveled = 0
    for pos in order:
        next_val = mapping[pos]

        # Just subtract the values to get distance traveled
        compare = next_val - position_val

        # If the robot would travel negative distance (or 0), wrap around
        if compare < 1:
            compare += 6

        distance_traveled += compare

        position_val = next_val
    return distance_traveled

# Task 1: find total distance traveled
print("====================================")
print("Task 1:")
for order in orders:
    print(f"{order} has distance {get_distance(order)}")

# Task 2: rearrange the order to get the longest distance
#  We can kinda cheat here by just adding as many of the previous color possible,
#   ie all r, then all v, then all b, etc.
print("====================================")
print("Task 2:")
for order in orders:

    # Get a count of all the colors in the original order
    counts = {}
    for i in order:
        if i not in counts:
            counts[i] = 0
        counts[i] += 1

    # Create new order by appending as many of the next best colors possible
    new_order = ''
    ordered_colors = ['r', 'v', 'b', 'g', 'y', 'o']  # List of best next colors
    for color in ordered_colors:
        if color not in list(counts.keys()):
            continue
        new_order = new_order + ''.join([color for i in range(0, counts[color])])
    print(f"{order} has new order {new_order} with distance {get_distance(new_order)}")