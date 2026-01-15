def expand_lsystem(axiom, rules, iterations):
    current = axiom

    for _ in range(iterations):
        next_string = []

        for symbol in current:
            if symbol in rules:
                next_string.append(rules[symbol])
            else:
                next_string.append(symbol)

        current = "".join(next_string)

    return current
if __name__ == "__main__":
    axiom = "F"
    rules = {
        "F": "F+F--F+F"
    }
    iterations = 2

    result = expand_lsystem(axiom, rules, iterations)
    print(result)