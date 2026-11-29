"""Finite structural diagnostic, not a bound on candidate automata."""
from itertools import product

def reach(trans, start):
    reached = {start}
    todo = [start]
    for q in todo:
        for r in trans[q]:
            if r not in reached:
                reached.add(r)
                todo.append(r)
    return reached

def path(trans, u, v):
    todo = [(u, ())]
    seen = {u}
    for q, letters in todo:
        if q == v:
            return letters
        for i, r in enumerate(trans[q]):
            if r not in seen:
                seen.add(r)
                todo.append((r, letters + (i,)))
    raise AssertionError("missing return")

def run(trans, q, word):
    for a in word:
        q = trans[q][a]
    return q

automata = pumps = 0
for n in range(1,5):
    for data in product(range(n),repeat=2*n):
        trans = list(zip(data[::2],data[1::2]))
        reached = reach(trans,trans[0][0])
        for q in reached:
            K = reach(trans,q)
            if not all(q in reach(trans,r) for r in K):
                continue
            assert all(v in K for r in K for v in trans[r])
            T = (1,) + path(trans,trans[q][1],q)
            assert 1 in T and run(trans,q,T)==q
            for length in range(1,n+1):
                D=(0,)*length
                if run(trans,q,D)!=q:
                    continue
                assert run(trans,q,D+T)==q
                assert (D+T).count(0)-T.count(0)==length
                pumps+=1
        automata+=1
assert automata==1+2**4+3**6+4**8
print(automata, "binary transition graphs;",pumps,"a-cycle return checks")
