import numpy as np
from cases.two_bus import lines
from src.powerflow.ybus import build_ybus

Ybus = build_ybus(lines)

v1_angle = np.radians(0)
v1_real = 1.0*np.cos(v1_angle)
v1_imag = 1.0*np.sin(v1_angle)
v2_angle = np.radians(-3)
v2_real = 0.95*np.cos(v2_angle)
v2_imag = 0.95*np.sin(v2_angle)

V = np.array([v1_real+v1_imag*1j, v2_real+v2_imag*1j])
print(V)

I = Ybus @ V
S = V * np.conj(I)

print(I)
print(S)
