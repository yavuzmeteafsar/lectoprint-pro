---
name: "lectoprint-pro"
description: Lectoprint Pro turns course material into a printable PDF for learning a topic, in two modes. Learning explains every topic with its formal source definitions, then in plain words, then solves the source's own questions. Recitation walks through recitation or homework questions with the answer first, step-by-step reasoning, the theory behind each question and likely exam variants. English, hybrid TR+EN or Turkish. Use when the user names Lectoprint Pro, or asks for a topic learning PDF, konu anlatım PDF'i, recitation PDF'i or a step-by-step homework explanation PDF.
---

# Lectoprint Pro

Lectoprint Pro (v2.0.0) produces a printable PDF whose only job is to make a topic understood. It has exactly two modes:

- **Learning** — teaches the topics of slides, book chapters or notes.
- **Recitation** — teaches through the questions of a recitation, homework or problem set.

There are no quick reviews, no generated question banks and no true/false or multiple-choice drills. Everything the skill needs is in this file plus `scripts/doc_builder.py` next to it.

## 1. Start: ask once, then work

Ask the questions below **in a single message**. Skip any the request already answers. If the user says "you decide", use the defaults.

1. **Mode** — "Learning (topic explanation) or Recitation (question-by-question explanation)?" Default: Learning when only slides or notes are given, Recitation when a question set is given.
2. **Language** — "The default is English. Would you like hybrid (Turkish explanations with the English originals) or fully Turkish instead?" Default: `en`.
3. **Figures** — only if the source has slides or PDF pages with figures: "Should I include figures from the slides as screenshots?" Default: yes.

If the answer to 3 is **no**, say in one sentence before starting, in the chosen language: *"No screenshots will be added. Figures that can be redrawn exactly (automata, graphs, networks) will still be drawn; for the rest a line points to the source page."*

Also settle from context: the **topic title** (cover, footer, file name) and the **source** (uploaded files, project files or this conversation).

## 2. What the document is for

Keep this purpose in mind for every decision; it is a reminder of intent, not a number to hit.

The document should be **shorter and denser than reading the source plus a pile of practice questions**, and it should leave the reader understanding the topic, not just having seen it. Everything in the source is explained; nothing is added only to fill space. When the document grows, the growth should come from explanation and worked solutions, never from extra questions or repetition. When it needs to shrink, cut repetition and padding, never a definition, a term or a figure.

## 3. Language modes

| | `en` (default) | `hybrid` | `tr` |
|---|---|---|---|
| Explanations (including plain words) | English | Turkish | Turkish |
| Source quotes (`src_box`) | Original only | Original English, then Turkish translation | Turkish only (translated if the source is English) |
| Technical terms | English | Kept in English; Turkish in parentheses at first definition | Turkish; English in parentheses at first definition |
| Question texts, answers, variants | English | English (reasoning around them in Turkish) | Turkish |
| Fixed labels | English | Turkish | Turkish |

Pass the mode to the builder: `Doc(..., lang="en" | "hybrid" | "tr")`.

### 3.1 Terms

- **en**: use the source's terms as they are.
- **hybrid**: never translate a technical term that appears in English in the source. At its **first definition** add the Turkish in parentheses — "virtual file system (sanal dosya sistemi)". After that keep the English term inside Turkish sentences — "Bu mount point'e bağlanan…", "VFS'in dispatch ettiği…". Do not repeat the parenthesis.
- **tr**: the reverse. Use the established Turkish term and give the English once, at the first definition. Acronyms (NFS, VFS, RPC, CPU) stay as they are. A Turkish source is quoted directly.

### 3.2 Turkish text (hybrid and tr)

- Real Turkish characters everywhere: ç ğ ı İ ö ş ü Ç Ğ Ö Ş Ü — cover, headings, table headers, box titles, captions.
- Upper case: i → İ, ı → I. Python's `.upper()` gets this wrong; write upper-case headings by hand.
- Suffixes after an apostrophe follow pronunciation: NFS'in, VFS'e, RPC'nin, 3'ün.
- Only the DejaVu fonts registered by the builder. Built-in PDF fonts cannot draw ğ ı İ ş.

### 3.3 All modes

- No Unicode sub/superscript characters (₀₁²); use `<sub>` and `<super>`. Symbols like ε δ Σ ∅ → ∪ draw directly.
- Display maths goes through `math()` (matplotlib mathtext: no `\iff`, `\text{}` or matrices; use `\Leftrightarrow`, `\mathrm{}`, and a `grid()` for matrices). `formula()` is for step-by-step plain-text calculations.

## 4. Source discipline

- Use only the methods shown in the source. Do not switch to an outside method the instructor may not accept.
- Quote definitions, theorems and question texts **verbatim** and label them ("Ch. 15, slide 21", "HW15 – Q15.8").
- Label everything that is not in the source: your own questions and variants are **Original question**, filled-in gaps are **Assumption**, plain-words explanations carry their fixed "not in the source" tag.
- If the source has a mistake — a typo, a wrong value, or an official answer that does not answer its question — quote the source as it is, then give the correct version in a `warn_box`, based on the source's own slides where possible.
- **No source for definitions.** If the user gives questions without the slides or chapter behind them, put a `warn_box` at the start of the first section: *"No lecture slides were provided; definitions are explained without a source and may differ from the course's wording."* (in the chosen language). Every definition then carries "(not from a source)" instead of a slide number. Never invent a slide number.

## 5. Learning mode

Each topic section (`sec_hdr` with `DEEP`), in this order:

1. **Formal explanation** — what the concept is and why it exists, connected to the previous topic. Every definition from the source in a `src_box`, verbatim, with its slide or page. **Every term** the source uses for this topic appears and is explained; parameters, operations or lists go in a `def_tbl`. Figures that belong to the topic go here (Section 7).
2. **Plain words** — `plain_box(text, breaks)`: the same idea explained to someone with no background, through an everyday analogy or situation ("a library's single catalogue for books on different floors" for VFS). One or two short paragraphs. `breaks` is one sentence on where the analogy stops being true. The builder adds the "not in the source" tag and the reminder to write the formal definition in the exam.
3. **Reinforcement with the source's questions** — the questions and worked examples that belong to this topic, solved right here:
   - Order of preference: (1) questions in the source (end-of-chapter homework list, exercises, recitation questions given with the slides), (2) the source's worked examples turned into questions, (3) only if a topic has neither, at most one or two clearly labelled **Original question**s.
   - The number of questions follows the source, not a fixed count. Never pad.
   - **Verbal questions** (definition, interpretation, inference, "why"): `q_box` with the question verbatim → `answer_box` with the full answer → `why_box` explaining why the answer is what it is, tied to the definitions above.
   - **Numerical or multi-step questions**: `q_box` → `answer_box` with the final result → `h3(S["steps"])` then the steps, one operation per step, every intermediate result in a `grid`, `formula` or `math` box. Never jump to "the result is…".
4. **Boxes as needed** — traps in `warn_box`, shortcuts in `tip_box`, comparisons in `info_box`.

Style notes:
- **Programming**: explain what a code block will do before it, then walk through it after it. No comments inside code blocks. Run every runnable example.
- **Commands/workflow**: purpose first, then flags in a table, then a scenario "you ran X, then Y, the result is Z".
- **Conceptual**: say what each diagram represents and how to read it.

After the topic sections:
- **Glossary** — `sec_hdr(no, title, bg=PRIMARY)`; *Glossary* / *Tanım Sözlüğü*. Every concept defined in the source, in source order, in one `grid`. Headers — en: `["Term", "Definition", "Source"]`; hybrid: `["Term", "Definition (kaynaktaki İngilizce)", "Kaynak"]`; tr: `["Terim", "Tanım", "Kaynak"]`. Widths `[1.6, 4.5, 0.8]`, `mono_cols=[2]`. Distinguishing keywords in `<b>`. Then a short **Commonly confused pairs** / *Karıştırılan kavram çiftleri* table `["Pair", "Distinguishing point"]` / `["Çift", "Ayırt edici nokta"]`, preceded by `d.add(CondPageBreak(9 * cm))`.
- **Key Exam Points** — always last, `sec_hdr(no, title, bg=SUMMARY)`; *Key Exam Points* / *Sınav Kritik Noktaları*. One `hl_box` per point.

## 6. Recitation mode

Each question of the set is its own section (`sec_hdr(no, "Q15.8 — short title", bg=DEEP)`), in the set's order:

1. **Question** — `q_box` with the question verbatim and its label.
2. **Answer** — `answer_box` with the complete answer, first, before any reasoning. If the set has an official answer, quote it in a `src_box`; if it is wrong or does not answer the question, follow Section 4 and give the correct answer in the `answer_box`.
3. **Step by step** — `h3(S["steps"])`, then each step: what is done and **why** it is done. Verbal questions get a reasoning chain (what the question really asks → which concept applies → how it leads to the answer); numerical ones get one operation per step with every intermediate value in a box.
4. **The theory behind it** — `h3` with the topic name, then the formal definitions the question rests on (`src_box`, verbatim, slide numbers, all terms) and a `plain_box`. Only as much theory as this question needs. If an earlier question already explained a concept, do not repeat it: write "See Q15.5" / "bkz. Q15.5" and add only what is new.
5. **How it could change in the exam** — `variants(items, intro)`:
   - Numerical or multi-step question: the single most likely variant (a changed value, condition or direction), solved completely in its `answer` text, with the step that changes highlighted.
   - Verbal question: two to four variants that ask the same idea from another angle, each with a full answer.
   - `intro` is one or two sentences naming what an examiner is likely to change and the trap hidden in it.

After the questions:
- **Key Exam Points** — last section, `bg=SUMMARY`, one `hl_box` per point, drawn from all questions.

No glossary in Recitation mode unless the user asks for one.

## 7. Figures

Every figure in the source that belongs to the material being explained must appear, unless the user said no. Describing a figure only in words loses direction, sign and label information.

- **Redraw** with `diagram()` only when it can be reproduced exactly (automata, state diagrams, directed networks). Names, directions and labels must match.
- **Screenshot** everything else with `image()`. If unsure, screenshot.
- **Cropping**: render the page at low resolution to find the figure, then crop only the figure at high resolution: `pdftoppm -png -r 200 -f N -l N -x X -y Y -W W -H H -singlefile source.pdf fig_sN` (pixels at 200 dpi). Open every crop: labels, arrows and values all inside, nothing cut at the edges, no extra text. Convert `.pptx` with `soffice --headless --convert-to pdf` first.
- **Placement**: in the formal explanation of the topic it belongs to, or right after the `q_box` of the question it belongs to.
- **Caption**: source and page — "Source: Ch. 15, slide 7 (screenshot)" / "(redrawn)".
- Verify everything read off a figure; if ambiguous, say so in a `warn_box` as an Assumption.
- If the user said **no**: redraw what `diagram()` can reproduce; for the rest write "See source, p.N".
- Never invent figures. An added explanatory drawing gets the caption "Not in the source, added for explanation".

## 8. Verification

- Every calculation or algorithm result (tables, traces, numeric answers, code output) is computed by a separate script and compared before it goes into the PDF.
- Runnable code is run.

## 9. Build

1. Find the builder: `find / -path /proc -prune -o -name doc_builder.py -path "*lectoprint-pro*" -print 2>/dev/null`. Copy it **unchanged** into a working folder (e.g. `./lectoprint_pro_<topic>/`).
   If it is not found, the skill was installed without its `scripts/` folder. Do not rewrite the builder and do not start the PDF. Send this message in the user's language and stop:

   > Lectoprint Pro is installed incompletely: its PDF builder (`scripts/doc_builder.py`) is missing. This happens when only SKILL.md is uploaded instead of the zip. To fix it:
   > 1. In **Customize → Skills**, delete the current Lectoprint Pro skill.
   > 2. Download **lectoprint-pro.zip** from https://github.com/yavuzmeteafsar/lectoprint-pro/releases/latest (not the "Source code" files).
   > 3. Do **not** unzip it. If your browser unzipped it, download it again with another browser.
   > 4. Go to **Customize → Skills → + → Create skill → Upload a skill** and upload the zip as it is.
   > 5. Come back and say "continue"; your earlier choices will be kept.
2. Write the content in `build.py`. For long sources split it: one `sec_NN.py` per topic or question, each defining `def add(d):`, called in order from `build.py`. Every file stays complete; a section that does not fit one response gets its own file. Files are UTF-8.
3. `python3 build.py`.

### Doc API

| Method | Purpose |
|---|---|
| `Doc(path, footer_text, title, author, lang)` | The document. `lang`: `"en"`, `"hybrid"`, `"tr"`. `d.S` holds the fixed labels of the mode (e.g. `d.S["steps"]`). |
| `cover(title_lines, sub, info_lines, bottom=None)` | Cover. 1–3 title lines; put the mode in `sub`. The Lectoprint Pro logo, version and repository address are drawn automatically. |
| `toc([(no, title), ...])` | Contents page. Every `sec_hdr` also becomes a PDF bookmark. |
| `sec_hdr(no, text, bg=DEEP)` | Section bar. `DEEP` topics or questions, `PRIMARY` glossary, `SUMMARY` key points. |
| `h2`, `h3`, `body`, `bullets([..])`, `sp(h)` | Headings, paragraphs, lists. Mini-HTML: `<b>`, `<i>`, `<sub>`, `<super>`, `<font color>`. |
| `src_box(orig, tr=None, src)` | Verbatim source quote; `tr` is its Turkish translation; the builder shows what the mode requires. |
| `plain_box(text, breaks, exam_note=True)` | Plain-words explanation with the fixed "not in the source" tag, the "where the analogy breaks" line and the exam reminder. |
| `q_box(label, lines)` | Question box (source question, Original question). |
| `answer_box(text, title=None)` | Green box with the full answer; it comes right after its `q_box`. |
| `why_box(text, title=None)` | Yellow box with the reasoning behind a verbal answer. |
| `variants([(question, answer), ...], intro=None)` | Recitation's "How it could change in the exam" block: heading, intro, each variant as an Original-question box plus its answer. |
| `info_box(title, text)`, `warn_box(text)`, `tip_box(text)`, `hl_box(text, title)` | Coloured boxes; `text` is a string or a list of paragraphs. |
| `formula(lines)` / `math(lines, fs=13)` | Step-by-step monospace box / LaTeX-style display maths. |
| `def_tbl([(left, right), ...], w0)` | Two-column definition table. |
| `grid(header, rows, widths, mono_cols, hl_rows, red_rows, green_rows, caption)` | General table with yellow / red / green row highlights. |
| `code_block_hl(code, lang, label)` | Highlighted code: python, java, c, cpp, javascript, sql, bash, matlab, verilog, vhdl. Lines starting with `!!` are red. |
| `diagram(w, h, states, edges, caption)` | State diagram / directed network (below). |
| `image(path, width_frac, caption)` | Cropped figure; `width_frac` of the text width (default 0.75). |
| `add(flowable)`, `page_break()`, `build()` | Raw flowable (e.g. `CondPageBreak`), page break, write the PDF. |

### Diagrams

- `states`: `(name, x, y, flags)`; flags `("start",)`, `("acc",)`, `("start", "acc")`, `()` or `{"start": 1, "sdir": 215}`.
- `edges`: `dict(s=source, d=target, l=label, bend=curvature, lp=label position 0–1, off=label offset, ang=loop direction)`.
- Opposite arrows: same positive `bend` (10–16). Loops near the edge: turn inward with `ang` or increase `h`. Crossing edges: `lp` 0.25–0.4. Check every diagram in the preview.

## 10. Check and deliver

1. Preview: `pdftoppm -png -r 60 out.pdf prev/pg`, combine pages into sheets of six with PIL and look at each; diagram- and table-heavy pages at `-r 110`. Look for overflowing text, broken tables, overlapping labels, empty pages.
2. **Structure check.** Learning: every topic has a formal part with its `src_box` definitions, a `plain_box`, and its source questions solved with answer first; glossary and key points are present. Recitation: every question has question → answer → step by step → theory → variants, and repeated theory points back with "See Qn".
3. **Coverage check.** Every term and definition in the source appears; every figure is in the PDF (drawn, screenshot or "see source" line) and every crop is complete; every source question is solved.
4. **Language check.** `pdffonts out.pdf` lists only embedded DejaVu fonts. In hybrid and tr, `pdftotext out.pdf -` contains no ASCII-flattened Turkish ("Donusum", "Adim", "icin", "cunku"). In tr, no untranslated English sentences outside acronyms and first-definition parentheses.
5. Fix and rebuild if needed.
6. Copy the PDF to the outputs folder with a meaningful name (e.g. `OS_Ch15_File_System_Internals_Learning.pdf`) and send it.
7. In the reply, state only the page count, the sections covered, any source mistakes found and any assumptions. Do not repeat the content.
