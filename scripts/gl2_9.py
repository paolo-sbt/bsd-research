#!/usr/bin/env python3
"""Finite group data for the 3-adic image certificate (p = 3) of scripts/padic_mult.py.

G = GL_2(Z/9), K = ker(G -> GL_2(F_3)) (order 81, abelian, = {1 + 3A}).
Enumerates every subgroup H of G with H K = G and H != G, completely:
  (1) H cap K is normal in H and is normalised by K (K abelian), hence normal in HK = G, so it is
      one of the conjugation-stable subgroups V of K; these are found by brute force over all
      subgroups of K = (Z/3)^4 (all F_3-subspaces).
  (2) For fixed generators g1, g2 of GL_2(F_3) and any lifts h1, h2 in H, H = <h1, h2, H cap K>
      (an element of H is a word in g1, g2 modulo K; the same word in h1, h2 differs from it by
      an element of H cap K).  So H = <h1, h2, V> for some V from (1) and lifts h1, h2 of g1, g2.
  All <h1, h2, V> with V != K are generated (lifts taken modulo V) and kept when proper and
  with H K = G.
For each such H the set TD(H) = {(tr h mod 9, det h mod 9) : h in H} is computed.  A prime l
not dividing 3 N_E with (a_l mod 9, l mod 9) not in TD(H) shows that the image of rho_{E,9} is
not contained in H (Frobenius at l has that trace and determinant, and TD is conjugation-invariant;
the enumeration lists all subgroups, not classes).
Also checks [G, G] = SL_2(Z/9).

Usage: python3 scripts/gl2_9.py   -> data/padic_mult/gl2_9.json
"""
import itertools, json, os

M = 9


def mul(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % M, (a[0] * b[1] + a[1] * b[3]) % M,
            (a[2] * b[0] + a[3] * b[2]) % M, (a[2] * b[1] + a[3] * b[3]) % M)


def det(a):
    return (a[0] * a[3] - a[1] * a[2]) % M


def tr(a):
    return (a[0] + a[3]) % M


def inv(a):
    d = pow(det(a), -1, M)
    return (a[3] * d % M, -a[1] * d % M, -a[2] * d % M, a[0] * d % M)


def red3(a):
    return tuple(t % 3 for t in a)


G = [a for a in itertools.product(range(M), repeat=4) if det(a) % 3]
I = (1, 0, 0, 1)
K = [a for a in G if red3(a) == I]


def closure(gens):
    S = {I}
    frontier = [I]
    gens = list(gens)
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = mul(x, g)
                if y not in S:
                    S.add(y)
                    new.append(y)
        frontier = new
    return frozenset(S)


def main():
    assert len(G) == 3888 and len(K) == 81
    # (1) conjugation-stable subgroups of K: subspaces of F_3^4 via A, 1 + 3A
    vecs = [A for A in itertools.product(range(3), repeat=4)]
    to_k = lambda A: tuple((I[i] + 3 * A[i]) % M for i in range(4))
    def add(span, v):
        return frozenset(tuple((a[i] + c * v[i]) % 3 for i in range(4)) for a in span for c in range(3))
    zero = frozenset([(0, 0, 0, 0)])
    subs, layer = {zero}, {zero}
    while layer:
        nxt = set()
        for S in layer:
            for v in vecs:
                if v not in S:
                    T = add(S, v)
                    if T not in subs:
                        nxt.add(T)
        subs |= nxt
        layer = nxt
    assert len(subs) == 1 + 40 + 130 + 40 + 1
    stable = []
    for Vs in subs:
        Vk = frozenset(to_k(A) for A in Vs)
        if all(mul(mul(g, v), inv(g)) in Vk for g in G for v in Vk):
            stable.append(Vk)
    stable.sort(key=len)
    # (2) generators of GL_2(F_3) as elements of G with entries in {0,1,2}
    g1, g2 = (1, 1, 0, 1), (0, 1, 1, 0)   # [1 1;0 1], [0 1;1 0] generate GL_2(F_3)
    G3 = {red3(a) for a in G}
    assert len(closure([g1, g2]) ) and {red3(x) for x in closure([g1, g2])} == G3
    found = set()
    for V in stable:
        if len(V) == 81:
            continue
        lifts1 = [mul(g1, k) for k in K]
        lifts2 = [mul(g2, k) for k in K]
        Vg = []
        for v in sorted(V):
            if v not in closure(Vg):
                Vg.append(v)
        seen1 = set()
        for h1 in lifts1:
            c1 = frozenset(mul(h1, v) for v in V)
            if c1 in seen1:
                continue
            seen1.add(c1)
            seen2 = set()
            for h2 in lifts2:
                c2 = frozenset(mul(h2, v) for v in V)
                if c2 in seen2:
                    continue
                seen2.add(c2)
                H = closure([h1, h2] + Vg)
                if len(H) < len(G) and {red3(x) for x in H} == G3:
                    found.add(H)
    TDG = {(tr(a), det(a)) for a in G}
    rows = []
    for H in sorted(found, key=len):
        td = {(tr(a), det(a)) for a in H}
        rows.append({"order": len(H), "cap_K": len({h for h in H if red3(h) == I}),
                     "det_onto": len({det(h) for h in H}) == 6,
                     "missing_tr_det": sorted(TDG - td)})
    # commutator subgroup of G
    comm = closure({mul(mul(a, b), mul(inv(a), inv(b))) for a in G[::7] for b in G[::11]})
    SL = [a for a in G if det(a) == 1]
    comm_ok = comm == frozenset(SL) or (len(comm) == len(SL) and all(det(c) == 1 for c in comm))
    out = {"G_order": len(G), "K_order": len(K), "stable_subgroups_of_K": [len(V) for V in stable],
           "proper_H_with_HK_eq_G": len(rows), "H": rows,
           "commutator_subgroup_is_SL2": comm_ok, "SL2_order": len(SL),
           "H_with_no_missing_pair": sum(1 for r in rows if not r["missing_tr_det"])}
    os.makedirs("data/padic_mult", exist_ok=True)
    tmp = "data/padic_mult/gl2_9.json.part"
    json.dump(out, open(tmp, "w"), indent=1)
    os.replace(tmp, "data/padic_mult/gl2_9.json")
    print(json.dumps({k: v for k, v in out.items() if k != "H"}, indent=1))
    for r in rows[:10]:
        print(r["order"], r["cap_K"], r["det_onto"], len(r["missing_tr_det"]))


if __name__ == "__main__":
    main()
