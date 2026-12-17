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
    for from_bus, to_bus, r, x in lines:
        z = r + (x*1j)
        y = 1 / z
        print(y)
        a = from_bus - 1
        b = to_bus - 1
        Ybus[a, a] += y
        Ybus[b, b] += y
        Ybus[a, b] -= y
        Ybus[b, a] -= y
    print(Ybus)
    return Ybus