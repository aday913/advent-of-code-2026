# Gather the data
with open('data', 'r') as data:
    d = [int(i.strip()) for i in data]
    d.sort()

    # Create a dictionary of the count for each ID
    counts = {}
    for i in d:
        if i not in counts:
            counts[i] = 0
        counts[i] += 1

    # Task 1: find the 3 most common IDs
    most_common = []
    iteration = 1
    while iteration < 4:  # While loop looking for maximum count, ran 3 times
        maximum = 0
        val = None
        for num in counts:
            if counts[num] > maximum:
                maximum = counts[num]
                val = num
        most_common.append(val)
        del counts[val]
        print(f"Found most common number is {val} on iteration {iteration}")
        iteration += 1

    # Multiply the values
    print('==================================')
    print(most_common[0] * most_common[1] * most_common[2])
    print('==================================')

    # Task 2: find the 3 least common IDs
    least_common = []
    iteration = 1
    while iteration < 4:
        minimum = 10000000000000000
        val = None
        for num in counts:
            if counts[num] < minimum:
                minimum = counts[num]
                val = num
        least_common.append(val)
        del counts[val]
        print(f"Found least common number is {val} on iteration {iteration}")
        iteration += 1

    print('==================================')
    print(least_common[0] * least_common[1] * least_common[2])
