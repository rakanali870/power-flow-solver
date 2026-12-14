import sys

import matplotlib
import numpy
import pandapower as pp
import pandapower.networks as pn
import pandas
import scipy

print("Python    ", sys.version.split()[0])
for mod in (numpy, scipy, pandas, matplotlib, pp):
    print(f"{mod.__name__:10s}", mod.__version__)

# Solve the IEEE 9-bus test case: your own solver will reproduce this table later
net = pn.case9()
pp.runpp(net)
print(net.res_bus[["vm_pu", "va_degree"]].round(4))