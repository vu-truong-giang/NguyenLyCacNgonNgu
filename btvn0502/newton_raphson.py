def cube_root(x, epsilon=1e-6):
    guess = x / 3 if x != 0 else 0

    while True:
        next_guess = (2 * guess + x / (guess * guess)) / 3
        if abs(next_guess - guess) < epsilon:
            return next_guess
        guess = next_guess


# test
print(cube_root(27))   # ≈ 3
print(cube_root(8))    # ≈ 2