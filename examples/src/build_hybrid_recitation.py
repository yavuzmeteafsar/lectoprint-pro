import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "lectoprint-pro", "scripts"))
import doc_builder as db
import notes as n

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "LectoprintPro_Hybrid_Recitation.pdf")
d = db.Doc(OUT, "Lectoprint Pro örneği · Finite Automata: NFA → DFA · Recitation (TR+EN)", "Finite Automata: NFA to DFA", "Lectoprint Pro", lang="hybrid")
d.cover(["Finite Automata", "NFA → DFA"], "Recitation modu · soru soru anlatım",
        ["Mod: Recitation · Hibrit (TR + EN)", "Kaynak: Lectoprint örnekleriyle aynı özgün örnek notlar", "Sorular: bu örnek için yazılmış 3 soruluk recitation"])
d.toc([("1", "Q1 — NFA for strings ending in 01"), ("2", "Q2 — Subset construction"), ("3", "Q3 — ε-closure and ε-NFA to DFA"),
       ("4", "Sınav Kritik Noktaları")])

d.sec_hdr("1", "Q1 — NFA for strings ending in 01")
d.q_box(n.REC["en"] + " – Q1 (" + n.ref("en", 2) + ", Example 1)", n.EX1)
d.answer_box("N = ({q0, q1, q2}, {0, 1}, δ, q0, {q2}): q0'da 0 ve 1 için self-loop, q0 →0 q1 ve q1 →1 q2.")
d.diagram(390, 105, n.NFA_STATES, n.NFA_EDGES, "Kaynak: Örnek notlar, s.2 (yeniden çizim)")
d.h3(d.S["steps"])
d.bullets(["<b>Soru aslında ne istiyor?</b> Son iki sembolü 01 olan her string kabul edilmeli, diğerleri reddedilmeli.",
           "<b>Hangi kavram?</b> NFA, sonraki durum olarak bir küme seçebilir; kabul için tek bir çalışmanın F'de bitmesi yeter. Bu yüzden suffix'in nereden başladığını \"tahmin\" edebiliriz.",
           "<b>Prefix:</b> q0'daki 0, 1 self-loop'u istediği kadar sembolü okur.",
           "<b>Tahmin:</b> bir 0 okununca q0 aynı zamanda q1'e gider (\"bu 0 sondan ikinci sembol\").",
           "<b>Doğrulama:</b> q1'den 1 ile q2'ye gidilir; q2'nin hiç geçişi yoktur, yani 01'den sonra sembol gelirse o çalışma ölür."])
d.h3("NFA tanımı")
d.src_box(n.NFA_DEF, n.NFA_DEF_TR, n.ref("en", 2))
d.plain_box("NFA'yı bir labirente giren bir arkadaş grubu gibi düşün: her çatalda grup ikiye ayrılır, çıkmaza giren düşer. Bir kişi bile çıkışa ulaşırsa labirent çözülmüştür.",
            "gerçek arkadaşlar her yolu yürümek için zaman harcar; NFA bir modeldir ve onu simüle etmek dal sayısı kadar iş demektir.")
d.variants([("Build an NFA over Σ = {0, 1} that accepts exactly the strings ending in 00.",
             "Yalnızca son kenar değişir: q0'da 0, 1 self-loop, q0 →0 q1, <b>q1 →0 q2</b>, F = {q2}. Suffix'i durum zinciri olarak yazma kalıbı aynı kalır."),
            ("Build an NFA that accepts exactly the strings containing 01 as a substring.",
             "q0 →0 q1 →1 q2 zinciri aynı; fark şu: <b>q2'ye de 0, 1 self-loop</b> eklenir, çünkü 01'den sonra ne gelirse gelsin string kabul edilmeli.")],
           "Sınavda genellikle suffix değişir (01 yerine 00, 011) ya da \"biten\" yerine \"içeren\" sorulur. Tuzak: \"içeren\" sorusunda kabul durumuna self-loop koymayı unutmak.")

d.sec_hdr("2", "Q2 — Subset construction")
d.q_box(n.REC["en"] + " – Q2 (" + n.ref("en", 3) + ", Example 2)", n.EX2)
d.answer_box(["Üç ulaşılabilir durum: {q0} (başlangıç), {q0, q1} ve {q0, q2} (kabul).",
              "δ<sub>D</sub>: {q0} →0 {q0, q1}, →1 {q0}; {q0, q1} →0 {q0, q1}, →1 {q0, q2}; {q0, q2} →0 {q0, q1}, →1 {q0}."])
d.diagram(390, 105, n.NFA_STATES, n.NFA_EDGES, "Q1'deki NFA N (yeniden çizim, s.2)")
d.h3(d.S["steps"])
d.body("<b>Adım 1. Başlangıç.</b> NFA q0'da başladığı için DFA yalnızca q0'ı içeren kümede başlar.")
d.formula(["start = {q0}"])
d.body("<b>Adım 2. {q0}'dan geçişler.</b> Kümedeki her durumun NFA geçişlerinin birleşimi alınır.")
d.formula(["δD({q0}, 0) = {q0, q1}    yeni", "δD({q0}, 1) = {q0}"])
d.body("<b>Adım 3. {q0, q1}'den geçişler.</b> q1'in 0 ile geçişi yok (∅ katar), 1 ile q2'yi katar.")
d.formula(["δD({q0,q1}, 0) = {q0, q1} ∪ ∅ = {q0, q1}", "δD({q0,q1}, 1) = {q0} ∪ {q2} = {q0, q2}    yeni"])
d.body("<b>Adım 4. {q0, q2}'den geçişler.</b> q2'nin geçişi yok; yeni küme çıkmadığı için yapı durur.")
d.formula(["δD({q0,q2}, 0) = {q0, q1}", "δD({q0,q2}, 1) = {q0}"])
d.body("<b>Adım 5. Kabul durumları.</b> Yalnızca {q0, q2}, q2 ∈ F<sub>N</sub>'yi içerir.")
d.grid(["DFA state", "0", "1"], n.TABLE, widths=[2, 2, 2], green_rows=(2,), caption="D'nin geçiş tablosu (→ başlangıç, * ve yeşil: kabul); bir script 8 uzunluğa kadar tüm string'lerde doğruladı")
d.diagram(440, 150, n.DFA_STATES, n.DFA_EDGES, "Subset construction ile elde edilen DFA D")
d.h3("Subset construction")
d.src_box(n.SUBSET_DEF, n.SUBSET_DEF_TR, n.ref("en", 3))
d.plain_box("Bir arkadaş grubunun hangi odalarda olabileceğini bir tahtaya yazdığını düşün. Her sembolde tahtayı silip ulaşabilecekleri odaları yazarsın. Tahtadaki liste DFA durumudur; listede bir çıkış odası varsa kazanılmıştır.",
            "tahtada en fazla 2<super>n</super> farklı liste olabilir, ama yalnızca gerçekten ulaşılan listeler kurulur.")
d.warn_box("2<super>3</super> = 8 yalnızca üst sınır. {q1}, {q2} ve ∅'ye hiç ulaşılmıyor; bunları DFA durumu olarak yazmak sık yapılan bir sınav hatası.")
d.variants([("Convert the NFA for strings ending in 00 (q0 loop on 0, 1; q0 →0 q1; q1 →0 q2) to a DFA.",
             "Yine üç durum: {q0}, {q0, q1}, <b>{q0, q1, q2}</b> (kabul). Değişen adım: δD({q0,q1}, 0) = {q0, q1} ∪ {q2} = {q0, q1, q2}; bu küme 0 ile kendine, 1 ile {q0}'a gider. (Script ile doğrulandı.)")],
           "Sınavda NFA'nın bir kenarı değişir ve ulaşılabilir küme sayısı değişebilir. Tuzak: yeni bir küme çıktığında onun da iki geçişini hesaplamayı unutmak.")

d.sec_hdr("3", "Q3 — ε-closure and ε-NFA to DFA")
d.q_box(n.REC["en"] + " – Q3 (" + n.ref("en", 4) + ")", n.REC3)
d.diagram(390, 105, n.ENFA_STATES, n.ENFA_EDGES, "ε-NFA E (soru metninden çizildi)")
d.answer_box(["ε-closure(p0) = {p0, p1}.",
              "DFA: başlangıç {p0, p1}; {p0, p1} →a {p0, p1}, →b {p2}; {p2} →a,b ∅; ∅ →a,b ∅. Kabul durumu: {p2}. E'nin dili a*b."])
d.h3(d.S["steps"])
d.body("<b>Adım 1. Başlangıç kümesi.</b> ε-NFA'da başlangıç {p0} değil, ε-closure(p0)'dır: p0'ın kendisi ve ε ile ulaşılan p1.")
d.formula(["start = ε-closure(p0) = {p0, p1}"])
d.body("<b>Adım 2. {p0, p1}'den geçişler.</b> Önce sembolle geçilir, sonra sonucun ε-closure'ı alınır.")
d.formula(["a: δ(p0,a) ∪ δ(p1,a) = {p0} ∪ ∅ = {p0}  →  ε-closure = {p0, p1}",
           "b: δ(p0,b) ∪ δ(p1,b) = ∅ ∪ {p2} = {p2}  →  ε-closure = {p2}    yeni"])
d.body("<b>Adım 3. {p2}'den geçişler.</b> p2'nin geçişi yok; sonuç ∅, yani ölü durum.")
d.formula(["δD({p2}, a) = ∅    δD({p2}, b) = ∅    yeni", "δD(∅, a) = δD(∅, b) = ∅"])
d.grid(["DFA state", "a", "b"], n.ETABLE, widths=[2, 2, 2], green_rows=(1,), caption="E'den elde edilen DFA (script ile 8 uzunluğa kadar a*b ile karşılaştırıldı)")
d.diagram(440, 130, n.EDFA_STATES, n.EDFA_EDGES, "ε-NFA E'den elde edilen DFA")
d.h3("ε-closure")
d.src_box(n.EPS_DEF, n.EPS_DEF_TR, n.ref("en", 4))
d.plain_box("ε-geçişi ücretsiz bir döner kapı gibidir: jeton vermeden geçersin. ε-closure(q), q'dan yalnızca ücretsiz kapılarla gidebileceğin bütün odalardır; durduğun oda da dahil.",
            "ε-geçişleri tek yönlüdür; p0'dan p1'e kapı olması p1'den p0'a dönebileceğin anlamına gelmez.")
d.body("Subset construction'ın kendisi için bkz. Q2; burada yeni olan tek şey her adımdan sonra ε-closure almaktır.")
d.variants([("Add an ε-move from p2 back to p0. What is the DFA state reached from the start on b?",
             "δ(·, b) yine {p2} verir, ama artık ε-closure({p2}) = <b>{p2, p0, p1}</b>. Değişen adım Adım 2'deki b satırıdır; sonuç kümesi kapanış alınmadan bırakılırsa yanlış olur.")],
           "Sınavda bir ε-kenarı eklenir ya da çıkarılır. Tuzak: ε-closure'ı yalnızca başlangıçta alıp her geçişten sonra almamak.")

d.sec_hdr("4", "Sınav Kritik Noktaları", bg=db.SUMMARY)
for t, x in [("NFA tasarımı", "\"…ile biten\": başlangıçta self-loop + suffix zinciri. \"…içeren\": kabul durumuna da self-loop."),
             ("Subset construction", "Başlangıç {q0}; δ<sub>D</sub>(S, a) = ∪ δ<sub>N</sub>(p, a); S ∩ F<sub>N</sub> ≠ ∅ ise kabul. Yalnızca ulaşılabilir kümeleri kur."),
             ("ε-NFA", "Başlangıç ε-closure(q0); her geçişten sonra yeniden ε-closure al. ∅ ölü durumdur ve δ<sub>D</sub>'yi tam tutar.")]:
    d.hl_box(x, t)
d.build()
print(OUT)
