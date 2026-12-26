<p align="center"><img src="docs/logo.svg" width="128" alt="Lectoprint Pro logo"></p>

<h1 align="center">Lectoprint Pro</h1>

<p align="center"><b>Understand the topic, not just the slides.</b></p>

<p align="center"><a href="#english">English</a> · <a href="#turkce">Türkçe</a></p>

<a id="english"></a>

A Claude skill that turns lecture slides, textbook chapters, recitations or homework sets into a printable PDF whose only job is to make a topic understood.

*Lecto-* comes from Latin *lectus*, "read", the same root as *lecture*.

Lectoprint Pro is the learning-focused sibling of **Lectoprint**. Lectoprint builds study notes, quick reviews and question banks; Lectoprint Pro has no quick reviews and no generated question drills. It explains every topic and solves the questions the source already has. Looking for study notes or a question bank? See the [Lectoprint README](https://github.com/yavuzmeteafsar/lectoprint#readme).

## Two modes

| Mode | For | Each section contains |
|---|---|---|
| **Learning** | Slides, chapters, notes | Formal explanation with the source's definitions quoted verbatim → the same idea in plain words → the source's own questions solved, answer first |
| **Recitation** | Recitation, homework or problem sets | The question verbatim → the full answer first → step-by-step reasoning → the theory behind it → how it could change in the exam |

Learning mode ends with a glossary and key exam points; Recitation mode ends with key exam points.

## Three language modes

| Mode | Explanations | Source quotes | Questions and answers |
|---|---|---|---|
| English (default) | English | Original | English |
| Hybrid | Turkish | Original English + Turkish translation | English, as in the exam |
| Turkish | Turkish | Turkish | Turkish |

## What sets it apart

- **Answer first.** Every question shows the complete answer before the reasoning, then explains why it is the answer.
- **Plain words, clearly labelled.** Each topic gets an everyday explanation, tagged "not in the source", with a line on where the analogy stops being true and a reminder to write the formal definition in the exam.
- **Source discipline.** Definitions and question texts are quoted verbatim with their slide or page. Anything not in the source is labelled Original question or Assumption.
- **Source mistakes are flagged.** Typos, wrong values or official answers that do not answer their question are quoted as they are, then corrected in a warning box.
- **Figures stay in.** Automata, state diagrams and networks are redrawn exactly; everything else is cropped from the source.
- **Every calculation is checked by a script** before it goes into the PDF.
- Real maths (LaTeX-style formulas) and syntax highlighting for Python, Java, C, C++, JavaScript, SQL, Bash, MATLAB, Verilog and VHDL.

## Install on claude.ai

1. Download [`lectoprint-pro.zip`](https://github.com/yavuzmeteafsar/lectoprint-pro/releases/latest/download/lectoprint-pro.zip) from the latest release. Do not use the "Source code" downloads; they contain the whole repository.
2. In Claude, go to **Customize → Skills**, click **+**, choose **Create skill → Upload a skill**, and upload the zip.
3. Code execution must be on (**Settings → Capabilities** on individual plans; an owner enables it for Team and Enterprise).

> [!IMPORTANT]
> Upload the zip itself, not the `SKILL.md` inside it and not an unpacked folder. The skill needs both `SKILL.md` and `scripts/doc_builder.py`; with `SKILL.md` alone it cannot build PDFs and will ask you to reinstall. Safari can unzip downloads automatically: if you end up with a `lectoprint-pro` folder instead of `lectoprint-pro.zip`, download it again or turn off "Open safe files after downloading".

To build the zip yourself, from the repository root:

```
zip -r lectoprint-pro.zip lectoprint-pro -x "*.DS_Store"
```

## Use

Attach your material and ask, for example:

- "Use Lectoprint Pro on these slides."
- "Recitation PDF for this homework, hybrid mode."
- "Bu slaytlardan Türkçe konu anlatım PDF'i hazırla."

Lectoprint Pro asks up to three short questions first (mode, language, figures) and skips any you already answered.

## Repository layout

```
lectoprint-pro/              the skill (this folder is what goes into the zip)
  SKILL.md                   instructions Claude follows
  scripts/doc_builder.py     PDF builder (ReportLab)
docs/logo.svg                logo
```

## License

[MIT](LICENSE). The PDFs use the DejaVu fonts installed on the system; they are not bundled and are covered by their own [license](https://dejavu-fonts.github.io/License.html).

---

<a id="turkce"></a>

## Türkçe

Ders slaytlarını, kitap bölümlerini, recitation'ları ya da ödev setlerini tek amacı bir konuyu anlatmak olan, basılabilir bir PDF'e çeviren bir Claude skill'i.

*Lecto-*, Latince "okunmuş" anlamına gelen *lectus*'tan gelir; *lecture* kelimesiyle aynı köktür.

Lectoprint Pro, **Lectoprint**'in öğrenmeye odaklanan kardeşidir. Lectoprint çalışma notu, hızlı tekrar ve soru bankası üretir; Lectoprint Pro'da hızlı tekrar ve üretilmiş soru setleri yoktur. Her konuyu anlatır ve kaynağın zaten sorduğu soruları çözer. Çalışma notu ya da soru bankası mı arıyorsun? [Lectoprint README](https://github.com/yavuzmeteafsar/lectoprint#readme)'sine bak.

### İki mod

| Mod | Ne için | Her bölümde |
|---|---|---|
| **Learning** | Slaytlar, kitap bölümleri, notlar | Kaynağın tanımları birebir alıntılanarak resmi anlatım → aynı fikir basit anlatımla → kaynağın kendi soruları, önce cevap |
| **Recitation** | Recitation, ödev veya problem setleri | Soru birebir → önce tam cevap → adım adım çözüm → arkasındaki teori → sınavda nasıl değişebilir |

Learning modu tanım sözlüğü ve sınav kritik noktalarıyla, Recitation modu sınav kritik noktalarıyla biter.

### Üç dil modu

| Mod | Açıklamalar | Kaynak alıntıları | Sorular ve cevaplar |
|---|---|---|---|
| İngilizce (varsayılan) | İngilizce | Orijinal | İngilizce |
| Hibrit | Türkçe | İngilizce orijinal + Türkçe çeviri | Sınavdaki gibi İngilizce |
| Türkçe | Türkçe | Türkçe | Türkçe |

### Farkı ne?

- **Önce cevap.** Her soruda önce tam cevap gelir, sonra neden o cevap olduğu açıklanır.
- **Basit anlatım, açıkça etiketli.** Her konunun günlük hayattan bir anlatımı vardır; "kaynakta yok" etiketiyle, benzetmenin nerede bozulduğunu söyleyen bir satırla ve sınavda resmi tanımı yazma hatırlatmasıyla.
- **Kaynak disiplini.** Tanımlar ve soru metinleri slayt ya da sayfa numarasıyla birebir alıntılanır. Kaynakta olmayan her şey Özgün soru ya da Varsayım olarak etiketlenir.
- **Kaynak hataları işaretlenir.** Yazım hataları, yanlış değerler ya da sorusunu cevaplamayan resmi cevaplar olduğu gibi alıntılanır, sonra bir uyarı kutusunda düzeltilir.
- **Şekiller kaybolmaz.** Otomatlar, durum diyagramları ve ağlar birebir yeniden çizilir; geri kalan her şey kaynaktan kırpılır.
- **PDF'e giren her hesap önce bir script ile doğrulanır.**
- Gerçek matematik (LaTeX tarzı formüller) ve Python, Java, C, C++, JavaScript, SQL, Bash, MATLAB, Verilog ile VHDL için kod renklendirme.

### claude.ai'ye kurulum

1. Son sürümden [`lectoprint-pro.zip`](https://github.com/yavuzmeteafsar/lectoprint-pro/releases/latest/download/lectoprint-pro.zip)'i indir. "Source code" dosyalarını kullanma; onların içinde bütün repo var.
2. Claude'da **Customize → Skills**'e git, **+**'ya tıkla, **Create skill → Upload a skill**'i seç ve zip'i yükle.
3. Kod çalıştırma (code execution) açık olmalı (bireysel planlarda **Settings → Capabilities**; Team ve Enterprise'da yönetici açar).

> [!IMPORTANT]
> İçindeki `SKILL.md`'yi ya da açılmış klasörü değil, zip'in kendisini yükle. Skill'in hem `SKILL.md`'ye hem `scripts/doc_builder.py`'ye ihtiyacı var; yalnızca `SKILL.md` ile PDF üretemez ve yeniden kurmanı ister. Safari indirilen zip'leri otomatik açabilir: `lectoprint-pro.zip` yerine bir `lectoprint-pro` klasörü görürsen dosyayı tekrar indir ya da "İndirdikten sonra güvenli dosyaları aç" ayarını kapat.

Zip'i kendin oluşturmak için repo kökünde:

```
zip -r lectoprint-pro.zip lectoprint-pro -x "*.DS_Store"
```

### Kullanım

Materyalini ekle ve örneğin şunu iste:

- "Use Lectoprint Pro on these slides."
- "Bu ödev için recitation PDF'i, hibrit mod."
- "Bu slaytlardan Türkçe konu anlatım PDF'i hazırla."

Lectoprint Pro önce en fazla üç kısa soru sorar (mod, dil, şekiller) ve isteğinde zaten cevapladıklarını atlar.

### Repo yapısı

```
lectoprint-pro/              skill'in kendisi (zip'e giren klasör)
  SKILL.md                   Claude'un uyduğu talimatlar
  scripts/doc_builder.py     PDF oluşturucu (ReportLab)
docs/logo.svg                logo
```

### Lisans

[MIT](LICENSE). PDF'ler sistemde kurulu DejaVu fontlarını kullanır; fontlar pakete dahil değildir ve kendi [lisanslarına](https://dejavu-fonts.github.io/License.html) tabidir.
