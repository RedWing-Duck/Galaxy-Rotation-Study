"""mu(g) for the working law with a general switch steepness n (gap 5). Uses aqual.py unchanged."""
import numpy as np
from scipy.interpolate import interp1d
import aqual as Q

def law_n(gN, a0, gc, n): return gN + np.sqrt(gN * a0) / (1 + (gN / gc) ** n)

class MuN(Q.Mu):
    def __init__(self, a0, gc, n):
        self.a0, self.gc, self.n = a0, gc, n
        gN = np.logspace(-12, 8, 6001); g = law_n(gN, a0, gc, n)
        assert np.all(np.diff(g) > 0), "law not monotonic"
        self.lg, self.lmu = np.log(g), np.log(gN / g)
        self.f = interp1d(self.lg, self.lmu, bounds_error=False, fill_value=(self.lmu[0], 0.0))
    def g_of_gN(self, gN): return law_n(gN, self.a0, self.gc, self.n)
