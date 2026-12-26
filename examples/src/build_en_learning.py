import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "lectoprint-pro", "scripts"))
import doc_builder as db
import notes as n

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "LectoprintPro_EN_Learning.pdf")
d = db.Doc(OUT, "Lectoprint Pro sample · Finite Automata: NFA → DFA · Learning (EN)", "Finite Automata: NFA to DFA", "Lectoprint Pro", lang="en")
d.cover(["Finite Automata", "NFA → DFA"], "Learning mode · topic explanations",
        ["Mode: Learning · English (default)", "Source: the same original sample notes as the Lectoprint samples", "Questions: the source's own examples, solved answer first"])
d.toc([("1", "Deterministic Finite Automata"), ("2", "Nondeterministic Finite Automata"), ("3", "Subset Construction"),
       ("4", "ε-NFAs and ε-closure"), ("5", "Glossary"), ("6", "Key Exam Points")])

d.sec_hdr("1", "Deterministic Finite Automata")
d.body("A finite automaton is the simplest model of a machine with memory: a fixed, finite number of states, reading the input one symbol at a time. "
       "<b>Deterministic</b> means there is never a choice. Every later model in these notes is measured against the DFA, so its definition is the reference point.")
d.src_box(n.DFA_DEF, src=n.ref("en", 1))
d.def_tbl([("Q", "Finite set of states."), ("Σ", "Input alphabet: a finite, non-empty set of symbols."),
           ("δ", "Transition function Q × Σ → Q. It is <b>total</b>: exactly one next state for every (state, symbol) pair."),
           ("q<sub>0</sub>", "The single start state; it must be an element of Q."), ("F", "Accepting states, a subset of Q; it may be empty.")], 0.18)
d.body("A DFA accepts w when the single run that starts in q<sub>0</sub> and reads w ends in F. The extended transition function makes this precise:")
d.math([r"\hat\delta(q,\varepsilon)=q,\qquad \hat\delta(q,wa)=\delta(\hat\delta(q,w),a)", r"w\in L(A)\Leftrightarrow \hat\delta(q_0,w)\in F"])
d.plain_box("A DFA is a vending machine with buttons. Whatever state it is in, each button does exactly one thing, so pressing the same buttons in the same order always ends in the same place. "
            "The machine \"accepts\" your sequence if it ends in a state where a drink comes out.",
            "a vending machine can refuse a button or get stuck; a DFA never does, because δ is total.")
d.q_box("Original question · not in the source, added because this topic has no source question",
        ["A DFA has F = ∅. Which strings does it accept?"])
d.answer_box("None. It recognises the empty language ∅; not even the empty string ε is accepted.")
d.why_box("Acceptance means the run ends in F (p.1). With F = ∅ there is no state a run could end in, whatever the input. "
          "ε is accepted only when q<sub>0</sub> ∈ F, and that is impossible here.")
d.warn_box("∅ (no strings) and {ε} (only the empty string) are different languages. A DFA with q<sub>0</sub> ∈ F accepts ε; a DFA with F = ∅ accepts nothing.")

d.sec_hdr("2", "Nondeterministic Finite Automata")
d.body("Some languages are easier to describe by guessing. For \"strings that end in 01\" the natural idea is: read along, and at some point guess that the final 01 starts here. "
       "An NFA allows exactly that guess.")
d.src_box(n.NFA_DEF, src=n.ref("en", 2))
d.def_tbl([("P(Q)", "The power set of Q: δ returns a <b>set</b> of next states, possibly empty."),
           ("run", "One possible path through the NFA while reading w."),
           ("acceptance", "At least <b>one</b> run ends in F. Runs that die or end elsewhere do not matter.")], 0.18)
d.plain_box("An NFA is like sending a group of friends through a maze: at every fork the group splits, and a friend who hits a dead end simply drops out. "
            "If any one friend reaches the exit, the maze is solved.",
            "real friends take time to walk every branch; an NFA is a mathematical model, and simulating it costs as many paths as there are branches.")
d.q_box("Example 1 · " + n.ref("en", 2), n.EX1)
d.answer_box("N = ({q0, q1, q2}, {0, 1}, δ, q0, {q2}) with a self-loop on q0 for 0 and 1, q0 → q1 on 0, and q1 → q2 on 1.")
d.diagram(390, 105, n.NFA_STATES, n.NFA_EDGES, "NFA N for strings ending in 01 (redrawn, p.2)")
d.h3(d.S["steps"])
d.bullets(["<b>Read any prefix.</b> The self-loop on q0 for 0 and 1 lets the machine stay at the start for as long as it likes.",
           "<b>Guess where the suffix starts.</b> On a 0, q0 may also move to q1: the guess \"this 0 is the second-to-last symbol\".",
           "<b>Confirm the suffix.</b> From q1 a 1 reaches q2, the only accepting state.",
           "<b>Wrong guesses die.</b> q1 has no move on 0 and q2 has no moves at all, so a run that guessed too early ends with no state."])
d.why_box("The definition only needs <b>one</b> accepting run (p.2). For 1101 the run q0 →1 q0 →1 q0 →0 q1 →1 q2 accepts; the other runs dying does not matter.")

d.sec_hdr("3", "Subset Construction")
d.body("A machine cannot run on guesses, so the NFA has to become a DFA. The subset construction keeps track of <b>every state the NFA could be in at once</b>: one DFA state is a set of NFA states.")
d.src_box(n.SUBSET_DEF, src=n.ref("en", 3))
d.math([r"\delta_D(S,a)=\bigcup_{p\in S}\delta_N(p,a)", r"F_D=\{\,S\subseteq Q_N : S\cap F_N\neq\emptyset\,\}", r"|Q_D|\leq 2^{|Q_N|}"])
d.plain_box("Picture a whiteboard listing every room a group of friends might be in. Each time a symbol is read, you erase the list and write the rooms they could reach next. "
            "The list itself is the DFA state, and the group has \"won\" as soon as any room on the list is an exit.",
            "the whiteboard can hold at most 2<super>n</super> different lists, and in practice only the lists you actually reach are built.")
d.q_box("Example 2 · " + n.ref("en", 3), n.EX2)
d.answer_box(["Three reachable states: {q0} (start), {q0, q1} and {q0, q2} (accepting).",
              "δ<sub>D</sub>: {q0} →0 {q0, q1}, {q0} →1 {q0}; {q0, q1} →0 {q0, q1}, {q0, q1} →1 {q0, q2}; {q0, q2} →0 {q0, q1}, {q0, q2} →1 {q0}."])
d.h3(d.S["steps"])
d.body("<b>Step 1. Start state.</b> The NFA starts in q0, so the DFA starts in the set containing only q0.")
d.formula(["start = {q0}"])
d.body("<b>Step 2. Moves from {q0}.</b> Take the union of the NFA's moves from every state in the set.")
d.formula(["δD({q0}, 0) = δN(q0, 0) = {q0, q1}    new", "δD({q0}, 1) = δN(q0, 1) = {q0}"])
d.body("<b>Step 3. Moves from {q0, q1}.</b> q1 has no move on 0, so it adds ∅; on 1 it adds q2.")
d.formula(["δD({q0,q1}, 0) = {q0, q1} ∪ ∅ = {q0, q1}", "δD({q0,q1}, 1) = {q0} ∪ {q2} = {q0, q2}    new"])
d.body("<b>Step 4. Moves from {q0, q2}.</b> q2 has no moves, so only q0 contributes. No new set appears, so the construction stops.")
d.formula(["δD({q0,q2}, 0) = {q0, q1} ∪ ∅ = {q0, q1}", "δD({q0,q2}, 1) = {q0} ∪ ∅ = {q0}"])
d.body("<b>Step 5. Accepting states.</b> Only {q0, q2} contains q2 ∈ F<sub>N</sub>.")
d.grid(["DFA state", "0", "1"], n.TABLE, widths=[2, 2, 2], green_rows=(2,), caption="Transition table of D (→ start, * and green: accepting)")
d.diagram(440, 150, n.DFA_STATES, n.DFA_EDGES, "DFA D produced by the subset construction")
d.why_box("Each DFA state answers \"where could the NFA be now?\". {q0, q2} means the NFA could be in its accepting state, i.e. the last two symbols were 01. "
          "A script ran D against \"ends in 01\" on every binary string up to length 8; they agree on all of them.")
d.warn_box("2<super>3</super> = 8 is only an upper bound. {q1}, {q2} and ∅ are never reached here, so they are not states of D. Listing all 8 subsets is a common exam mistake.")

d.sec_hdr("4", "ε-NFAs and ε-closure")
d.body("Some constructions are simpler if the automaton may also move <b>without reading a symbol</b>. These ε-moves add no power, but the subset construction must follow them.")
d.src_box(n.EPS_DEF, src=n.ref("en", 4))
d.plain_box("An ε-move is a free sliding door: you can walk through it without paying a token. ε-closure(q) is every room you can reach from q through free doors only, including the room you are standing in.",
            "a door you can walk back through is not implied; ε-moves are one-way unless the automaton has one in each direction.")
d.tip_box("ε-closure(q) always contains q itself, because zero ε-moves are allowed.")
d.q_box("Original question · not in the source, added because this topic has no source question",
        ["In an ε-NFA, p0 has an ε-move to p1 and p1 has an ε-move to p2. What is ε-closure(p0)?"])
d.answer_box("ε-closure(p0) = {p0, p1, p2}.")
d.why_box("Zero moves give p0, one ε-move gives p1, and a second ε-move gives p2. Closures follow ε-moves in chains, not just one step (p.4).")

d.sec_hdr("5", "Glossary", bg=db.PRIMARY)
d.body("Every concept the sample notes define, in source order.")
d.grid(["Term", "Definition", "Source"],
       [["<b>DFA</b>", "5-tuple (Q, Σ, δ, q<sub>0</sub>, F) with a <b>total</b> δ : Q × Σ → Q", "p.1"],
        ["<b>accepting run</b>", "δ̂(q<sub>0</sub>, w) ∈ F", "p.1"],
        ["<b>NFA</b>", "like a DFA but δ : Q × Σ → <b>P(Q)</b>; accepts if <b>at least one</b> run ends in F", "p.2"],
        ["<b>subset construction</b>", "DFA whose states are <b>sets of NFA states</b>; start {q<sub>0</sub>}; δ<sub>D</sub>(S, a) = ∪ δ<sub>N</sub>(p, a)", "p.3"],
        ["<b>accepting DFA state</b>", "S with S ∩ F<sub>N</sub> ≠ ∅", "p.3"],
        ["<b>ε-closure(q)</b>", "states reachable from q by <b>zero or more</b> ε-moves", "p.4"]],
       [1.6, 4.5, 0.8], mono_cols=[2])
d.add(db.CondPageBreak(9 * db.cm))
d.h3("Commonly confused pairs")
d.body("Pairs that are easy to mix up in the exam:")
d.grid(["Pair", "Distinguishing point"],
       [["DFA / NFA", "<b>exactly one</b> next state vs <b>a set</b> of next states"],
        ["all runs / some run", "an NFA needs only <b>one</b> run in F"],
        ["2<super>n</super> / reachable", "2<super>n</super> is an <b>upper bound</b>; build only reachable sets"],
        ["∅ / {ε}", "no strings vs only the empty string"]], [2, 4.5], mono_cols=[])

d.sec_hdr("6", "Key Exam Points", bg=db.SUMMARY)
for t, x in [("DFA", "δ is total: one next state per (state, symbol). F = ∅ accepts nothing, not even ε."),
             ("NFA", "δ returns a set; acceptance needs only one run in F."),
             ("Subset construction", "Start {q<sub>0</sub>}, δ<sub>D</sub>(S, a) = ∪ δ<sub>N</sub>(p, a), accept if S ∩ F<sub>N</sub> ≠ ∅. Build only reachable sets."),
             ("ε-closure", "Close the start set and every result set under ε-moves; closures follow chains and include the state itself.")]:
    d.hl_box(x, t)
d.build()
print(OUT)
