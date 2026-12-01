from itertools import product

values = [False, True]

print("Enter truth values as 1 (True) or 0 (False)")

models = []

print("\nTRUTH TABLE")
print("-" * 75)
print(f"{'P':<8}{'Q':<8}{'R':<8}{'Q -> P':<12}{'P -> ~Q':<12}{'Q OR R':<12}{'KB':<8}")

for P, Q, R in product(values, repeat=3):

    s1 = (not Q) or P
    s2 = (not P) or (not Q)
    s3 = Q or R

    KB = s1 and s2 and s3

    print(f"{str(P):<8}{str(Q):<8}{str(R):<8}"
          f"{str(s1):<12}{str(s2):<12}{str(s3):<12}{str(KB):<8}")

    if KB:
        models.append((P, Q, R))

print("\nMODELS OF KB:")

for model in models:
    print(model)

# Entailment queries
query1 = all(R for P, Q, R in models)
query2 = all((not R) or P for P, Q, R in models)
query3 = all((not Q) or R for P, Q, R in models)

print("\nENTAILMENT RESULTS:")
print("KB entails R:", query1)
print("KB entails R -> P:", query2)
print("KB entails Q -> R:", query3)
