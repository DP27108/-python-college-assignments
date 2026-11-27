# Assignment 06: Implement two-variable functions using MUX truth-table logic
# SOP example from the write-up: Y = sum m(0,3)
# POS example from the write-up: Y = product M(0,3)

def sop(a, b):
    # Y is 1 for input combinations 00 and 11
    return int((a == 0 and b == 0) or (a == 1 and b == 1))

def pos(a, b):
    # Product of maxterms M(0,3): 0 at 00 and 11; 1 at 01 and 10
    return int((a != b))

print("A B | SOP sum m(0,3) | POS product M(0,3)")
for a in (0, 1):
    for b in (0, 1):
        print(a, b, "|", sop(a, b), "|", pos(a, b))
