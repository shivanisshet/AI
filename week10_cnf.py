
def eliminate_implication(p, q, r):
    # P -> (Q AND R)
    # Equivalent to NOT P OR (Q AND R)
    return ("NOT " + p + " OR (" + q + " AND " + r + ")")


def convert_to_cnf(p, q, r):
    # Distributive law:
    # A OR (B AND C) = (A OR B) AND (A OR C)

    return "(NOT " + p + " OR " + q + ") AND (NOT " + p + " OR " + r + ")"


print("Enter logical expression: P -> (Q AND R)")

p = input("Enter P: ")
q = input("Enter Q: ")
r = input("Enter R: ")

print("\nAfter eliminating implication:")
print(eliminate_implication(p, q, r))

print("\nCNF Expression:")
print(convert_to_cnf(p, q, r))
