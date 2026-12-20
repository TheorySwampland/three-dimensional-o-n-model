"""Finite field rank test for the two-port condition in resolvent.md."""
from itertools import product
import numpy as np

p = 1009

def distance(x):
    return sum(map(abs, x))

def edges(xs, ys):
    return (np.abs(np.array(xs)[:, None, :] - np.array(ys)[None, :, :]).sum(axis=2) == 1).astype(np.int64)

def eliminate(matrix, n):
    a = matrix.copy() % p
    r = 0
    for c in range(n):
        rows = np.flatnonzero(a[r:, c])
        if not rows.size:
            continue
        j = r + int(rows[0])
        a[[r,j]] = a[[j,r]]
        a[r] = a[r] * pow(int(a[r,c]), -1, p) % p
        rows = np.flatnonzero(a[:,c])
        rows = rows[rows != r]
        a[rows] = (a[rows] - a[rows, c, None] * a[r]) % p
        r += 1
    return r, a

def check(radius):
    points = list(product(range(-radius, radius+1), repeat=3))
    surface = [x for x in points if distance(x) == radius]
    region = [x for x in points if 1 < distance(x) < radius]
    ports = [(-1,0,0),(1,0,0)]
    h = edges(surface, region)
    f = edges(region, ports)
    n = len(region)
    a = np.diag(np.array([pow(2,(i+1)**3+17*i,p) for i in range(n)])) - edges(region, region)
    r, b = eliminate(np.column_stack((a,f)), n)
    assert r == n
    u = b[:,n:]
    v = h @ u % p
    # Rank after quotienting each row by scalar rescaling of v.
    assert np.all(np.any(v, axis=1))
    r, b = eliminate(np.column_stack((a,h.T)), n)
    w = b[:,n:].T
    jac = w * (v[:,0,None]*u[None,:,1]-v[:,1,None]*u[None,:,0]) % p
    jac = np.column_stack((jac, v[:,0]**2,v[:,1]**2,v[:,0]*v[:,1]))
    rank = eliminate(jac.T,len(surface))[0]
    print(radius,n,len(surface),rank)

if __name__ == '__main__':
    check(6)
