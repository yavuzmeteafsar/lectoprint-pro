from itertools import product

NFA = {("q0", "0"): {"q0", "q1"}, ("q0", "1"): {"q0"}, ("q1", "1"): {"q2"}}
ENFA = {("p0", "a"): {"p0"}, ("p1", "b"): {"p2"}}
EPS = {"p0": {"p1"}}


def closure(s):
    out, stack = set(s), list(s)
    while stack:
        for r in EPS.get(stack.pop(), ()):
            if r not in out:
                out.add(r); stack.append(r)
    return frozenset(out)


def subset(delta, start, sigma, acc, close=lambda s: frozenset(s)):
    s0 = close({start}); table = {}; todo = [s0]
    while todo:
        S = todo.pop(0)
        if S in table:
            continue
        table[S] = {}
        for a in sigma:
            T = close(set().union(*[delta.get((p, a), set()) for p in S]) if S else set())
            table[S][a] = T
            if T not in table:
                todo.append(T)
    return s0, table, {S for S in table if S & acc}


def run(s0, table, accs, w):
    S = s0
    for c in w:
        S = table[S][c]
    return S in accs


s0, t, F = subset(NFA, "q0", "01", {"q2"})
assert len(t) == 3, t
for n in range(9):
    for w in map("".join, product("01", repeat=n)):
        assert run(s0, t, F, w) == w.endswith("01"), w

e0, et, eF = subset(ENFA, "p0", "ab", {"p2"}, closure)
assert e0 == frozenset({"p0", "p1"}) and len(et) == 3, et
for n in range(9):
    for w in map("".join, product("ab", repeat=n)):
        assert run(e0, et, eF, w) == (len(w) >= 1 and w[-1] == "b" and set(w[:-1]) <= {"a"}), w

v_s0, v_t, v_F = subset({("q0", "0"): {"q0", "q1"}, ("q0", "1"): {"q0"}, ("q1", "0"): {"q2"}}, "q0", "01", {"q2"})
assert len(v_t) == 3
for n in range(9):
    for w in map("".join, product("01", repeat=n)):
        assert run(v_s0, v_t, v_F, w) == w.endswith("00"), w
print("subset 01:", {tuple(sorted(k)): {a: tuple(sorted(v)) for a, v in d.items()} for k, d in t.items()})
print("subset 00:", {tuple(sorted(k)): {a: tuple(sorted(v)) for a, v in d.items()} for k, d in v_t.items()})
print("eps:", {tuple(sorted(k)): {a: tuple(sorted(v)) for a, v in d.items()} for k, d in et.items()})
print("all checks passed")
