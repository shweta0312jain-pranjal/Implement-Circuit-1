
A = int(input("Enter A (0 or 1): "))
B = int(input("Enter B (0 or 1): "))
C = int(input("Enter C (0 or 1): "))

top_and = A & B
or_gate = B | C
bottom_and = B & C

mid_and = or_gate & bottom_and

Q = top_and | mid_and

print("Final Output Q =", Q)
