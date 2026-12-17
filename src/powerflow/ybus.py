import numpy as np

def build_ybus(lines):
    n = 0
    for line in lines:
        if line[0] > n: 
            n = line[0]
        if line[1] > n:
            n = line[1]
    print(n)
    Ybus = np.zeros((n, n), dtype=complex)
    print(Ybus)
    return lines