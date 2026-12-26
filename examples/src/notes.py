SRC = {"en": "Sample notes", "tr": "Örnek notlar"}
REC = {"en": "Sample recitation", "tr": "Örnek recitation"}


def ref(lang, p):
    return ("%s, p.%d" if lang != "tr" else "%s, s.%d") % (SRC["tr" if lang == "tr" else "en"], p)


DFA_DEF = "A DFA is a 5-tuple (Q, Σ, δ, q<sub>0</sub>, F) where Q is a finite set of states, Σ is the input alphabet, δ : Q × Σ → Q is the transition function, q<sub>0</sub> ∈ Q is the start state and F ⊆ Q is the set of accepting states."
DFA_DEF_TR = "Bir DFA, (Q, Σ, δ, q<sub>0</sub>, F) 5'li demetidir: Q sonlu bir durum kümesi, Σ girdi alfabesi, δ : Q × Σ → Q geçiş fonksiyonu, q<sub>0</sub> ∈ Q başlangıç durumu ve F ⊆ Q kabul durumları kümesidir."

NFA_DEF = "An NFA is a 5-tuple (Q, Σ, δ, q<sub>0</sub>, F) defined like a DFA, except that δ : Q × Σ → P(Q). The NFA accepts w if at least one run on w ends in a state of F."
NFA_DEF_TR = "Bir NFA, DFA gibi tanımlanan bir (Q, Σ, δ, q<sub>0</sub>, F) 5'li demetidir; farkı δ : Q × Σ → P(Q) olmasıdır. NFA, w üzerindeki en az bir çalışma F'deki bir durumda biterse w'yu kabul eder."

SUBSET_DEF = "Given an NFA N = (Q<sub>N</sub>, Σ, δ<sub>N</sub>, q<sub>0</sub>, F<sub>N</sub>), the subset construction builds a DFA D whose states are subsets of Q<sub>N</sub>, with start state {q<sub>0</sub>}, transitions δ<sub>D</sub>(S, a) = ∪<sub>p∈S</sub> δ<sub>N</sub>(p, a), and accepting states all S with S ∩ F<sub>N</sub> ≠ ∅."
SUBSET_DEF_TR = "Bir N = (Q<sub>N</sub>, Σ, δ<sub>N</sub>, q<sub>0</sub>, F<sub>N</sub>) NFA'sı verildiğinde subset construction, durumları Q<sub>N</sub>'nin alt kümeleri olan bir D DFA'sı kurar: başlangıç durumu {q<sub>0</sub>}, geçişler δ<sub>D</sub>(S, a) = ∪<sub>p∈S</sub> δ<sub>N</sub>(p, a), kabul durumları S ∩ F<sub>N</sub> ≠ ∅ olan bütün S'ler."

EPS_DEF = "ε-closure(q) is the set of states reachable from q by zero or more ε-transitions. For an ε-NFA the subset construction starts with ε-closure(q<sub>0</sub>) and uses δ<sub>D</sub>(S, a) = ε-closure(∪<sub>p∈S</sub> δ<sub>N</sub>(p, a))."
EPS_DEF_TR = "ε-closure(q), q'dan sıfır ya da daha fazla ε-geçişiyle ulaşılabilen durumların kümesidir. Bir ε-NFA için subset construction ε-closure(q<sub>0</sub>) ile başlar ve δ<sub>D</sub>(S, a) = ε-closure(∪<sub>p∈S</sub> δ<sub>N</sub>(p, a)) kullanır."

EX1 = "Build an NFA over Σ = {0, 1} that accepts exactly the strings ending in 01."
EX2 = "Convert the NFA N of Example 1 to a DFA using the subset construction. Build only the reachable states."
REC3 = "The ε-NFA E over Σ = {a, b} has states p0 (start), p1 and p2 (accepting), an ε-move from p0 to p1, a self-loop on p0 reading a, and a move from p1 to p2 reading b. Compute ε-closure(p0) and convert E to a DFA, building only the reachable states."

NFA_STATES = [("q0", 50, 50, ("start",)), ("q1", 190, 50, ()), ("q2", 330, 50, ("acc",))]
NFA_EDGES = [dict(s="q0", d="q0", l="0, 1", ang=90), dict(s="q0", d="q1", l="0"), dict(s="q1", d="q2", l="1")]

DFA_STATES = [("{q0}", 60, 85, ("start",)), ("{q0,q1}", 220, 85, ()), ("{q0,q2}", 380, 85, ("acc",))]
DFA_EDGES = [dict(s="{q0}", d="{q0}", l="1", ang=90), dict(s="{q0}", d="{q0,q1}", l="0"),
             dict(s="{q0,q1}", d="{q0,q1}", l="0", ang=90), dict(s="{q0,q1}", d="{q0,q2}", l="1", bend=14),
             dict(s="{q0,q2}", d="{q0,q1}", l="0", bend=14), dict(s="{q0,q2}", d="{q0}", l="1", bend=52, lp=0.5)]

TABLE = [("→ {q0}", "{q0, q1}", "{q0}"), ("{q0, q1}", "{q0, q1}", "{q0, q2}"), ("* {q0, q2}", "{q0, q1}", "{q0}")]

ENFA_STATES = [("p0", 50, 50, ("start",)), ("p1", 190, 50, ()), ("p2", 330, 50, ("acc",))]
ENFA_EDGES = [dict(s="p0", d="p0", l="a", ang=90), dict(s="p0", d="p1", l="ε"), dict(s="p1", d="p2", l="b")]

EDFA_STATES = [("{p0,p1}", 60, 70, ("start",)), ("{p2}", 220, 70, ("acc",)), ("∅", 380, 70, ())]
EDFA_EDGES = [dict(s="{p0,p1}", d="{p0,p1}", l="a", ang=90), dict(s="{p0,p1}", d="{p2}", l="b"),
              dict(s="{p2}", d="∅", l="a, b"), dict(s="∅", d="∅", l="a, b", ang=90)]

ETABLE = [("→ {p0, p1}", "{p0, p1}", "{p2}"), ("* {p2}", "∅", "∅"), ("∅", "∅", "∅")]
