
# Forward Chaining in First Order Logic

def forward_chaining(kb):

    # Rule 1: Enemy(x, America) -> Hostile(x)
    for fact in kb[:]:
        if fact[0] == "Enemy" and fact[2] == "America":
            new_fact = ("Hostile", fact[1])
            if new_fact not in kb:
                kb.append(new_fact)
                print("Derived:", new_fact)

    # Rule 2: Missile(x) -> Weapon(x)
    for fact in kb[:]:
        if fact[0] == "Missile":
            new_fact = ("Weapon", fact[1])
            if new_fact not in kb:
                kb.append(new_fact)
                print("Derived:", new_fact)

    # Rule 3: Missile(x) AND Owns(A,x) -> Sells(Robert,x,A)
    for fact1 in kb[:]:
        for fact2 in kb[:]:
            if fact1[0] == "Missile" and fact2[0] == "Owns":
                if fact1[1] == fact2[2] and fact2[1] == "A":
                    new_fact = ("Sells", "Robert", fact1[1], "A")
                    if new_fact not in kb:
                        kb.append(new_fact)
                        print("Derived:", new_fact)

    # Rule 4: American(x) AND Weapon(y) AND
    # Sells(x,y,z) AND Hostile(z) -> Criminal(x)
    for fact1 in kb[:]:
        for fact2 in kb[:]:
            for fact3 in kb[:]:
                for fact4 in kb[:]:

                    if (fact1[0] == "American" and
                        fact2[0] == "Weapon" and
                        fact3[0] == "Sells" and
                        fact4[0] == "Hostile"):

                        if (fact1[1] == fact3[1] and
                            fact2[1] == fact3[2] and
                            fact3[3] == fact4[1]):

                            new_fact = ("Criminal", fact1[1])

                            if new_fact not in kb:
                                kb.append(new_fact)
                                print("Derived:", new_fact)

    return kb


# User Input
kb = []

n = int(input("Enter number of facts: "))

print("\nEnter facts:")
print("Examples: American Robert")
print("          Enemy A America")
print("          Owns A T1")
print("          Missile T1")

for i in range(n):
    fact = tuple(input("Enter fact: ").split())
    kb.append(fact)

# Display initial KB
print("\nInitial Knowledge Base:")
for fact in kb:
    print(fact)

# Apply Forward Chaining
print("\nForward Chaining:")
kb = forward_chaining(kb)

# User enters goal
print("\nEnter goal:")
goal = tuple(input().split())

# Check goal
if goal in kb:
    print("\nGoal Proved:", goal)
else:
    print("\nGoal Not Proved")
