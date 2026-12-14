# Original analysis routines

Selected functions from the first implementation, hiclass_pk.py. These excerpts show the method and depend on the original analysis environment. Use [the standalone program](reproduce.py) for the limited offline replay.

~~~python
def reldev(a, ref):
    """Amendment 1: evaluated only on ref k inside the common support of both spectra (no endpoint extension)."""
    lo, hi = max(a[0, 0], ref[0, 0]), min(a[-1, 0], ref[-1, 0])
    m = (ref[:, 0] >= lo) & (ref[:, 0] <= hi)
    lk = np.log(ref[m, 0])
    p = np.exp(np.interp(lk, np.log(a[:, 0]), np.log(a[:, 1])))
    return ref[m, 0], 100.0 * (p / ref[m, 1] - 1.0)

def at_k(k, dv, k0):
    """Value at k0 by log-k interpolation; None if k0 lies outside [k.min(), k.max()]."""
    if not (k[0] <= k0 <= k[-1]):
        return None
    return float(np.interp(np.log(k0), np.log(k), dv))

def crossings(k, dv):
    """Amendment 1: zero crossings by the bracket formula, valid for upward and downward crossings."""
    out = []
    for j in range(len(dv) - 1):
        a, b = dv[j], dv[j + 1]
        if a == 0:
            out.append(float(k[j]))
        elif a * b < 0:
            t = a / (a - b)
            out.append(float(np.exp(np.log(k[j]) + t * (np.log(k[j + 1]) - np.log(k[j])))))
    if len(dv) and dv[-1] == 0:
        out.append(float(k[-1]))
    return out
~~~
