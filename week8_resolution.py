
def negate(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


def resolve(ci, cj):
    resolvents = []

    for literal in ci:
        opposite = negate(literal)

        if opposite in cj:
            new_clause = (ci - {literal}) | (cj - {opposite})

            if not any(negate(x) in new_clause for x in new_clause):
                resolvents.append(frozenset(new_clause))

    return resolvents


def resolution(kb, query):

    clauses = set(kb)

    # Add negation of query
    clauses.add(frozenset([negate(query)]))

    print("\nInitial Clauses:")
    for clause in clauses:
        print(clause)

    while True:
        new = set()
        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):

                resolvents = resolve(clause_list[i], clause_list[j])

                for resolvent in resolvents:
                    if not resolvent:
                        print("\nEmpty clause obtained!")
                        print("Query is PROVED using Resolution.")
                        return True

                    new.add(resolvent)

        if new.issubset(clauses):
            print("\nNo new clauses generated.")
            print("Query cannot be proved.")
            return False

        print("\nNew Clauses:", new)
        clauses.update(new)


# Main Program
print("KNOWLEDGE BASE USING PROPOSITIONAL LOGIC")

n = int(input("\nEnter number of clauses: "))

kb = []

print("Enter clauses (use space between literals):")
print("Example: ~P Q")

for i in range(n):
    clause = input("Enter clause " + str(i + 1) + ": ").split()
    kb.append(frozenset(clause))

query = input("\nEnter query: ")

print("\nKnowledge Base:")
for clause in kb:
    print(clause)

print("\nQuery:", query)

resolution(kb, query)
