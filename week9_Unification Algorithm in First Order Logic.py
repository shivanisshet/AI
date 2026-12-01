
def unify(x, y, substitution=None):
    if substitution is None:
        substitution = {}

    if x == y:
        return substitution

    if isinstance(x, str) and x.islower():
        substitution[x] = y
        return substitution

    if isinstance(y, str) and y.islower():
        substitution[y] = x
        return substitution

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None

        for a, b in zip(x[1:], y[1:]):
            substitution = unify(a, b, substitution)

            if substitution is None:
                return None

        return substitution

    return None


# User Input
p1 = input("Enter first predicate: ")
args1 = input("Enter arguments of first predicate separated by space: ").split()

p2 = input("Enter second predicate: ")
args2 = input("Enter arguments of second predicate separated by space: ").split()

expr1 = (p1, *args1)
expr2 = (p2, *args2)

result = unify(expr1, expr2)

if result is not None:
    print("Unification Successful")
    print("Substitution:", result)
else:
    print("Unification Failed")
