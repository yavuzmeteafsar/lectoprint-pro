<p align="center"><img src="docs/logo.svg" width="128" alt="Lectoprint Pro logo"></p>

<h1 align="center">Lectoprint Pro</h1>

<p align="center"><b>Understand the topic, not just the slides.</b></p>

<p align="center"><a href="#english">English</a> · <a href="#turkce">Türkçe</a></p>

<a id="english"></a>

A Claude skill that turns lecture slides, textbook chapters, recitations or homework sets into a printable PDF whose only job is to make a topic understood.

*Lecto-* comes from Latin *lectus*, "read", the same root as *lecture*.

![Lectoprint Pro sample pages](docs/preview.png)

## Lectoprint or Lectoprint Pro?

Lectoprint Pro is the learning-focused sibling of [Lectoprint](https://github.com/yavuzmeteafsar/lectoprint). Both read the same material and keep the same source discipline; they differ in what the PDF is for.

| | [Lectoprint](https://github.com/yavuzmeteafsar/lectoprint) | Lectoprint Pro |
|---|---|---|
| Goal | Revise and test yourself | Understand the topic |
| Output | Full notes, quick review or question bank | Learning or Recitation |
| After each topic | Check Yourself: Definition · T/F · MC | Plain-words explanation, then the source's own questions solved |
| Questions | Generated to fixed counts | Only the source's questions; at most one or two labelled originals where a topic has none |
| Answers | Listed after the questions | Answer first, then why it is the answer |
| Homework and recitations | Treated as source material | Question by question: answer, steps, theory, likely exam variants |
| Pick it when | The exam is close and you want practice | You are learning the topic or working through a problem set |

Both comparisons below are built from the same sample notes on finite automata, so every difference comes from the skill, not from the source.

**The same topic, two endings.** Lectoprint closes the DFA topic with a ten-question check; Lectoprint Pro explains it in plain words and solves a question with the answer first.

![Lectoprint and Lectoprint Pro on the same topic](docs/compare-topic.png)

**The same question, two treatments.** Both work through the subset construction step by step. Lectoprint Pro then adds the theory behind the question, a plain-words picture and the most likely exam variant, solved.

![Lectoprint and Lectoprint Pro on the same question](docs/compare-question.png)

The left-hand pages come from Lectoprint's own [English full-notes sample](https://github.com/yavuzmeteafsar/lectoprint/blob/main/examples/Lectoprint_EN_Full_Notes.pdf).

## What it makes

**Two modes**

| Mode | For | Each section contains |
|---|---|---|
| **Learning** | Slides, chapters, notes | Formal explanation with the source's definitions quoted verbatim → the same idea in plain words → the source's own questions solved, answer first |
| **Recitation** | Recitation, homework or problem sets | The question verbatim → the full answer first → step-by-step reasoning → the theory behind it → how it could change in the exam |

Learning mode ends with a glossary and key exam points; Recitation mode ends with key exam points.

**Three language modes**, built for students in English-medium engineering programmes:

| Mode | Explanations | Source quotes | Questions and answers |
|---|---|---|---|
| English (default) | English | Original | English |
| Hybrid | Turkish | Original English + Turkish translation | English, as in the exam |
| Turkish | Turkish | Turkish | Turkish |

**What sets it apart**

- **Answer first.** Every question shows the complete answer before the reasoning, then explains why it is the answer.
- **Plain words, clearly labelled.** Each topic gets an everyday explanation, tagged *not in the source*, with a line on where the analogy stops being true and a reminder to write the formal definition in the exam.
- **Source discipline**: definitions and question texts are quoted verbatim with their slide or page; anything not in the source is labelled *Original question* or *Assumption*.
- **Source mistakes are flagged**: typos, wrong values or official answers that do not answer their question are quoted as they are, then corrected in a warning box.
- **Figures stay in**: automata, state diagrams and networks are redrawn exactly; everything else is cropped from the source.
- **Real maths and code**: LaTeX-style formulas, and syntax highlighting for Python, Java, C, C++, JavaScript, SQL, Bash, MATLAB, Verilog and VHDL.
- Every calculation in the PDF is **checked by a script** before it goes in.

## Samples

Both are generated from the same original sample notes on finite automata that Lectoprint's samples use:

- [English · Learning](examples/LectoprintPro_EN_Learning.pdf)
- [Hybrid · Recitation](examples/LectoprintPro_Hybrid_Recitation.pdf)

## Install on claude.ai

1. Download [`lectoprint-pro.zip`](https://github.com/yavuzmeteafsar/lectoprint-pro/releases/latest/download/lectoprint-pro.zip) from the latest release. Do not use the "Source code" downloads; they contain the whole repository.
2. In Claude, go to **Customize → Skills**, click **+**, choose **Create skill → Upload a skill**, and upload the zip.
3. Code execution must be on (**Settings → Capabilities** on individual plans; an owner enables it for Team and Enterprise).

> [!IMPORTANT]
> Upload **the zip itself**, not the SKILL.md inside it and not an unpacked folder. The skill needs both `SKILL.md` and `scripts/doc_builder.py`; with SKILL.md alone it cannot build PDFs and will ask you to reinstall. Safari can unzip downloads automatically: if you end up with a `lectoprint-pro` folder instead of `lectoprint-pro.zip`, download it again or turn off "Open safe files after downloading".

To build the zip yourself: `python3 tools/package.py` writes `dist/lectoprint-pro.zip`.

## Use

Attach your material and ask, for example:

- "Use Lectoprint Pro on these slides."
- "Recitation PDF for this homework, hybrid mode."
- "Bu slaytlardan Türkçe konu anlatım PDF'i hazırla."

Lectoprint Pro asks up to three short questions first (mode, language, figures) and skips any you already answered.

## Repository layout

```
lectoprint-pro/            the skill (this folder is what goes into the zip)
  SKILL.md                 instructions Claude follows
  scripts/doc_builder.py   PDF builder (ReportLab)
examples/                  sample PDFs
  src/                     the scripts that build them, and verify.py for their automata
docs/                      logo, preview and comparison images
tests/check_pdf.py         font, language and structure checks
tools/package.py           builds dist/lectoprint-pro.zip
```

## Development

```
pip install reportlab matplotlib
sudo apt-get install poppler-utils fonts-dejavu-core
python3 examples/src/verify.py
python3 examples/src/build_en_learning.py
python3 examples/src/build_hybrid_recitation.py
python3 tests/check_pdf.py examples/LectoprintPro_EN_Learning.pdf:en:4 examples/LectoprintPro_Hybrid_Recitation.pdf:hybrid:3
```

The number after the language is the expected count of plain-words boxes.

## License

[MIT](LICENSE). The PDFs use the DejaVu fonts installed on the system; they are not bundled and are covered by their own [license](https://dejavu-fonts.github.io/License.html).

---

<a id="turkce"></a>

## Türkçe

Ders slaytlarını, kitap bölümlerini, recitation'ları ya da ödev setlerini tek amacı bir konuyu anlatmak olan, basılabilir bir PDF'e çeviren bir Claude skill'i.

*Lecto-*, Latince "okunmuş" anlamına gelen *lectus*'tan gelir; *lecture* kelimesiyle aynı köktür.

### Lectoprint mi, Lectoprint Pro mu?

Lectoprint Pro, [Lectoprint](https://github.com/yavuzmeteafsar/lectoprint)'in öğrenmeye odaklanan kardeşidir. İkisi de aynı materyali okur ve aynı kaynak disiplinine uyar; farkları PDF'in ne için olduğundadır.

| | [Lectoprint](https://github.com/yavuzmeteafsar/lectoprint) | Lectoprint Pro |
|---|---|---|
| Amaç | Tekrar etmek ve kendini test etmek | Konuyu anlamak |
| Çıktı | Tam konu anlatımı, hızlı tekrar ya da soru bankası | Learning ya da Recitation |
| Her konudan sonra | Kendini Test Et: Tanım · D/Y · ÇS | Basit anlatım, ardından kaynağın kendi sorularının çözümü |
| Sorular | Sabit sayılara göre üretilir | Yalnızca kaynağın soruları; sorusu olmayan konuda en fazla bir iki etiketli özgün soru |
| Cevaplar | Sorulardan sonra listelenir | Önce cevap, sonra neden o cevap olduğu |
| Ödev ve recitation'lar | Kaynak materyal olarak işlenir | Soru soru: cevap, adımlar, teori, sınavda olası varyantlar |
| Ne zaman seçilir | Sınav yakın ve pratik istiyorsan | Konuyu öğreniyorsan ya da bir problem setini çözüyorsan |

Aşağıdaki iki karşılaştırma da sonlu otomatlarla ilgili aynı örnek notlardan üretildi; yani her fark kaynaktan değil, skill'den geliyor.

**Aynı konu, iki farklı bitiş.** Lectoprint DFA konusunu on soruluk bir testle kapatıyor; Lectoprint Pro konuyu basit anlatımla açıklıyor ve bir soruyu önce cevabı vererek çözüyor.

![Aynı konuda Lectoprint ve Lectoprint Pro](docs/compare-topic.png)

**Aynı soru, iki farklı işleyiş.** İkisi de subset construction'ı adım adım çözüyor. Lectoprint Pro ardından sorunun arkasındaki teoriyi, basit bir anlatımı ve sınavda en olası varyantı çözümüyle ekliyor.

![Aynı soruda Lectoprint ve Lectoprint Pro](docs/compare-question.png)

Soldaki sayfalar Lectoprint'in kendi [İngilizce tam konu anlatımı örneğinden](https://github.com/yavuzmeteafsar/lectoprint/blob/main/examples/Lectoprint_EN_Full_Notes.pdf) alındı.

### Ne üretir?

**İki mod**

| Mod | Ne için | Her bölümde |
|---|---|---|
| **Learning** | Slaytlar, kitap bölümleri, notlar | Kaynağın tanımları birebir alıntılanarak resmi anlatım → aynı fikir basit anlatımla → kaynağın kendi soruları, önce cevap |
| **Recitation** | Recitation, ödev veya problem setleri | Soru birebir → önce tam cevap → adım adım çözüm → arkasındaki teori → sınavda nasıl değişebilir |

Learning modu tanım sözlüğü ve sınav kritik noktalarıyla, Recitation modu sınav kritik noktalarıyla biter.

**Üç dil modu**, İngilizce eğitim veren mühendislik bölümlerindeki öğrenciler için:

| Mod | Açıklamalar | Kaynak alıntıları | Sorular ve cevaplar |
|---|---|---|---|
| İngilizce (varsayılan) | İngilizce | Orijinal | İngilizce |
| Hibrit | Türkçe | İngilizce orijinal + Türkçe çeviri | Sınavdaki gibi İngilizce |
| Türkçe | Türkçe | Türkçe | Türkçe |

**Farkı ne?**

- **Önce cevap.** Her soruda önce tam cevap gelir, sonra neden o cevap olduğu açıklanır.
- **Basit anlatım, açıkça etiketli.** Her konunun günlük hayattan bir anlatımı vardır; *kaynakta yok* etiketiyle, benzetmenin nerede bozulduğunu söyleyen bir satırla ve sınavda resmi tanımı yazma hatırlatmasıyla.
- **Kaynak disiplini**: tanımlar ve soru metinleri slayt ya da sayfa numarasıyla birebir alıntılanır; kaynakta olmayan her şey *Özgün soru* ya da *Varsayım* olarak etiketlenir.
- **Kaynak hataları işaretlenir**: yazım hataları, yanlış değerler ya da sorusunu cevaplamayan resmi cevaplar olduğu gibi alıntılanır, sonra bir uyarı kutusunda düzeltilir.
- **Şekiller kaybolmaz**: otomatlar, durum diyagramları ve ağlar birebir yeniden çizilir; geri kalan her şey kaynaktan kırpılır.
- **Gerçek matematik ve kod**: LaTeX tarzı formüller ve Python, Java, C, C++, JavaScript, SQL, Bash, MATLAB, Verilog ile VHDL için kod renklendirme.
- PDF'e giren her hesap önce **bir script ile doğrulanır**.

### Örnekler

İkisi de Lectoprint örneklerinin kullandığı, sonlu otomatlarla ilgili aynı özgün örnek notlardan üretildi:

- [İngilizce · Learning](examples/LectoprintPro_EN_Learning.pdf)
- [Hibrit · Recitation](examples/LectoprintPro_Hybrid_Recitation.pdf)

### claude.ai'ye kurulum

1. Son sürümden [`lectoprint-pro.zip`](https://github.com/yavuzmeteafsar/lectoprint-pro/releases/latest/download/lectoprint-pro.zip)'i indir. "Source code" dosyalarını kullanma; onların içinde bütün repo var.
2. Claude'da **Customize → Skills**'e git, **+**'ya tıkla, **Create skill → Upload a skill**'i seç ve zip'i yükle.
3. Kod çalıştırma (code execution) açık olmalı (bireysel planlarda **Settings → Capabilities**; Team ve Enterprise'da yönetici açar).

> [!IMPORTANT]
> İçindeki SKILL.md'yi ya da açılmış klasörü değil, **zip'in kendisini** yükle. Skill'in hem `SKILL.md`'ye hem `scripts/doc_builder.py`'ye ihtiyacı var; yalnızca SKILL.md ile PDF üretemez ve yeniden kurmanı ister. Safari indirilen zip'leri otomatik açabilir: `lectoprint-pro.zip` yerine bir `lectoprint-pro` klasörü görürsen dosyayı tekrar indir ya da "İndirdikten sonra güvenli dosyaları aç" ayarını kapat.

Zip'i kendin oluşturmak için: `python3 tools/package.py` komutu `dist/lectoprint-pro.zip` dosyasını yazar.

### Kullanım

Materyalini ekle ve örneğin şunu iste:

- "Use Lectoprint Pro on these slides."
- "Bu ödev için recitation PDF'i, hibrit mod."
- "Bu slaytlardan Türkçe konu anlatım PDF'i hazırla."

Lectoprint Pro önce en fazla üç kısa soru sorar (mod, dil, şekiller) ve isteğinde zaten cevapladıklarını atlar.

### Repo yapısı

```
lectoprint-pro/            skill'in kendisi (zip'e giren klasör)
  SKILL.md                 Claude'un uyduğu talimatlar
  scripts/doc_builder.py   PDF oluşturucu (ReportLab)
examples/                  örnek PDF'ler
  src/                     onları üreten script'ler ve otomatları doğrulayan verify.py
docs/                      logo, önizleme ve karşılaştırma görselleri
tests/check_pdf.py         font, dil ve yapı kontrolleri
tools/package.py           dist/lectoprint-pro.zip dosyasını oluşturur
```

### Geliştirme

```
pip install reportlab matplotlib
sudo apt-get install poppler-utils fonts-dejavu-core
python3 examples/src/verify.py
python3 examples/src/build_en_learning.py
python3 examples/src/build_hybrid_recitation.py
python3 tests/check_pdf.py examples/LectoprintPro_EN_Learning.pdf:en:4 examples/LectoprintPro_Hybrid_Recitation.pdf:hybrid:3
```

Dilden sonraki sayı, beklenen basit anlatım kutusu sayısıdır.

### Lisans

[MIT](LICENSE). PDF'ler sistemde kurulu DejaVu fontlarını kullanır; fontlar pakete dahil değildir ve kendi [lisanslarına](https://dejavu-fonts.github.io/License.html) tabidir.
