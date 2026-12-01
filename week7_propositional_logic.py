
from itertools import product

values = [False, True]

# User input
P_name = input("Enter first proposition: ")
Q_name = input("Enter second proposition: ")
R_name = input("Enter third proposition: ")

models = []

print("\nTRUTH TABLE")
print("-" * 75)

print(f"{P_name:<8}{Q_name:<8}{R_name:<8}"
      f"{Q_name+' -> '+P_name:<12}"
      f"{P_name+' -> ~'+Q_name:<12}"
      f"{Q_name+' OR '+R_name:<12}{'KB':<8}")

for P, Q, R in product(values, repeat=3):

    s1 = (not Q) or P
    s2 = (not P) or (not Q)
    s3 = Q or R

    KB = s1 and s2 and s3

    print(f"{str(P):<8}{str(Q):<8}{str(R):<8}"
          f"{str(s1):<12}{str(s2):<12}"
          f"{str(s3):<12}{str(KB):<8}")

    if KB:
        models.append((P, Q, R))

print("\nMODELS OF KB:")

for model in models:
    print(model)

# Entailment results
query1 = all(R for P, Q, R in models)
query2 = all((not R) or P for P, Q, R in models)
query3 = all((not Q) or R for P, Q, R in models)

print("\nENTAILMENT RESULTS:")
print("KB entails R:", query1)
print("KB entails R -> P:", query2)
print("KB entails Q -> R:", query3)
