def print_fibonacci(n):
    if n <= 0:
        print([])
        return

    if n == 1:
        print([0])
        return

    sequence = [0, 1]

    while len(sequence) < n:
        next_val = sequence[-1] + sequence[-2]
        sequence.append(next_val)

    print(sequence)
