"""Exact modular rank test for the four-port construction in resolvent.md."""
from itertools import product
import sys
import numpy as np

p = 1009
steps = [(x, y, z) for x, y, z in product((-1, 0, 1), repeat=3) if abs(x)+abs(y)+abs(z) == 1]

def norm(x):
    return sum(map(abs, x))

def near(x):
    return {tuple(a+b for a,b in zip(x,u)) for u in steps}

def links(rows, columns):
    out = np.zeros((len(rows),len(columns)))
    where = {y:j for j,y in enumerate(columns)}
    for i,x in enumerate(rows):
        for y in near(x):
            if y in where:
                out[i,where[y]] = 1
    return out

def mod(x):
    return x - p*np.floor(x/p)

def eliminate(a, n):
    # All arithmetic is exact in binary64. Each batched product sums
    # at most 64 products of residues, and divisions by p only give floors.
    a = mod(a)
    rank = 0
    for l in range(0,n,64):
        h = min(n, l+64)
        # Select independent original rows of this panel.
        panel = a[rank:,l:h].copy()
        m = rank
        pivots = []
        for col in range(h-l):
            r = len(pivots)
            c = np.flatnonzero(panel[r:,col])
            if not c.size:
                continue
            j = r+int(c[0])
            a[[j+m,r+m]] = a[[r+m,j+m]]
            panel[[j,r]] = panel[[r,j]]
            inv = pow(int(panel[r,col]), -1, p)
            panel[r] = mod(panel[r]*inv)
            panel[r+1:] = mod(panel[r+1:]-panel[r+1:,col,None]*panel[r])
            pivots.append(col+l)
        k = len(pivots)
        if k == 0:
            continue
        rows = slice(m,m+k)
        piv = np.column_stack((a[rows][:,pivots],np.eye(k)))
        for j in range(k):
            piv[j] = mod(piv[j]*pow(int(piv[j,j]), -1,p))
            c = piv[:,j].copy()
            c[j] = 0
            piv = mod(piv-c[:,None]*piv[j])
        assert np.array_equal(piv[:,:k],np.eye(k))
        solved = mod(piv[:,k:] @ a[rows,l:])
        mult = a[:,pivots].copy()
        a[:,l:] = mod(a[:,l:] - mult @ solved)
        a[rows,l:] = solved
        rank += k
    return rank, a

def check(radius):
    points = list(product(range(-radius,radius+1),repeat=3))
    surface = [x for x in points if norm(x)==radius]
    core = [x for x in product((-1,1),repeat=3) if np.prod(x)==1]
    ports = [[x]+sorted(y for y in near(x) if norm(y)==2) for x in core]
    marked = {x for group in ports for x in group}
    assert len(marked) == 16
    removed = set(steps) | {(0,0,0)} | marked
    removed.update({tuple(2*a for a in x) for x in steps})
    for x in core:
        removed.update(y for y in near(x) if norm(y)==4)
    region = [x for x in points if norm(x)<radius and x not in removed]
    for x in core:
        assert not (near(x)&set(region))
    for t in steps:
        assert not (near(t)&set(region))
    incidence = [[len(near(t)&set(g)) for g in ports] for t in steps]
    assert sorted(incidence)==sorted([list(row) for row in product((0,2),repeat=4) if sum(row)==4])
    h = links(surface,region)
    f = np.column_stack([links(region,g).sum(axis=1) for g in ports])
    n = len(region)
    a = np.diag(np.array([pow(2,(i+1)**3+17*i,p) for i in range(n)])) - links(region,region)
    print('size',radius,n,len(surface),flush=True)
    r, result = eliminate(np.column_stack((a,f,h.T)),n)
    assert r == n and np.array_equal(result[:,:n],np.eye(n))
    u = result[:,n:n+4]
    w = result[:,n+4:].T
    v = mod(h @ u)
    print('inverse', r,flush=True)
    assert np.all(np.any(v,axis=1))
    jac = []
    for i,vec in enumerate(v):
        j = int(np.flatnonzero(vec)[0])
        for l in range(4):
            if l==j:
                continue
            row = np.zeros(4)
            row[j],row[l] = -vec[l],vec[j]
            jac.append(np.concatenate((w[i]*(u @ row),np.outer(vec,row).ravel())))
    jac = np.array(jac)
    rank = eliminate(jac.T,len(jac))[0]
    print('quotient',rank,len(jac),flush=True)

if __name__ == '__main__':
    check(int(sys.argv[1]) if len(sys.argv)>1 else 12)
