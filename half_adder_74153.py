# Assignment 06: Half-adder truth table (logic equivalent of MUX implementation)

def half_adder(a, b):
    sum_bit = a ^ b
    carry_bit = a & b
    return sum_bit, carry_bit

print("A B | Sum Carry")
for a in (0, 1):
    for b in (0, 1):
        s, c = half_adder(a, b)
        print(a, b, "|", s, "   ", c)
