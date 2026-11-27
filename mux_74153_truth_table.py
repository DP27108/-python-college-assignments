# Assignment 06: Logic simulation of a 4:1 MUX (74LS153 truth table)
# This is a software truth-table check, not a substitute for wiring the IC in DELDsim.

def mux4(enable_n, s1, s0, d0, d1, d2, d3):
    # 74LS153 enable is active-low. If enable_n=1, output is LOW.
    if enable_n == 1:
        return 0
    selected = (s1 << 1) | s0
    return [d0, d1, d2, d3][selected]

print("Enable_n S1 S0 | D0 D1 D2 D3 | Y")
for enable_n in (0, 1):
    for s1 in (0, 1):
        for s0 in (0, 1):
            for data in (0, 1):
                # Show the selected data input as data, with other inputs X/not relevant.
                inputs = [0, 0, 0, 0]
                inputs[(s1 << 1) | s0] = data
                y = mux4(enable_n, s1, s0, *inputs)
                print(f"   {enable_n}      {s1}  {s0} | {inputs[0]}  {inputs[1]}  {inputs[2]}  {inputs[3]} | {y}")
