# Neon vs. DeepSeek vs. Helium Empirical Comparison Notes

Archived from the Wave 2 worker terminal (`structworker_63e20dee-3a4d-4c48-a6bc-8a2fd47ef3d1`) and consolidated with Wave 1 (`reviews/v2_wave1_review_ch01_06.md`) and Wave 2 (`reviews/v2_wave2_review_ch07_12.md`) audit outcomes.

These findings directly motivated the 5-stage hybrid workflow in [WAVE_WORKFLOW.md](WAVE_WORKFLOW.md) and the Phase 0 linter upgrades committed in `11d1b70`.

---

## 1. Quantitative Comparison (Wave 1 vs. Wave 2)

> Wave 2 Neon raw-draft metrics were measured directly by splitting Neon's pure-Hanzi draft per chapter with a stub appendix and running the real linters, so only narrative content checks counted.

| Measure | Wave 1: DeepSeek wrote + edited (Ch. 1–6) | Wave 2: Neon pure-Hanzi draft (Ch. 7–12) | Wave 2 after DeepSeek edit (pre-R1 audit) |
| --- | --- | --- | --- |
| `audit_grammar` errors at handoff | **0** (green on regex gates) | **398** (60 / 77 / 90 / 60 / 55 / 56) | **0** |
| Missing `{oc}` tags on `poyin` | **0** | **349** (100% of `poyin` occurrences) | **0** |
| `poyin` misreads | 1 (`明分 pən` → `bəns`) + 1 usage (`日上`) | ≈**100 / 349** would render wrong default (`度` 27, `夫` 10, `復` 9, `為` 6, `應` 6, `賈/分/譽` 4 each, `長/折/過/語` 3 each, `無/王/敗/解` 2 each, `見/坐/數/上/去/和/治/衣/種` 1 each) | **0** after semantic passes (1 non-`poyin` `句 krō` → `kros` caught in audit) |
| Premature syntax | 0 regex; 1 unflagged (`非不`), 1 borderline `可謂` (Ch. 5) | **11 regex groups**: `者`×3, `且`, `方`, `適`×2, `猶`, `豈`, `吾儕`, `然則`, `為…所`, `令`×4, `何其`; + unflagged `安` (interr), + 8 literal draft notes in prose | **0** (after clearing `可謂`, `原來`, `X然`, `弗出肆門`; Checker caught 1 remaining `弗敢誇空言`) |
| Required false-friend glosses | 4 blocker + ~14 minor missing | **29 / 29 missing**; 0 `⚠️` total | 0 missing; 12 / 18 / 22 / 16 / 17 / 23 cues (Checker caught unglossed `肆` / `不二價` / `善賈` / `知足` / `故事` / `既而`) |
| `[[...]]` morphology tags | compliant (Ch. 4–6: 7 / 8 / 8) | **0** (need 4–6) | 5 / 6 / 6 / 6 / 9 / 7 |
| Lexicon-missing chars | **0** | **8** (`瞪, 熔, 冷, 噗, 哧, 怎, 麼, 哪`; 11 occurrences) | **0** |
| Length (580–920 / 650–1020) | all in range | **5 / 6 below min** (543, 603, 525, 552, 570, 571) | all in range |
| Appendix / exercises | complete | only 重點 / 方向 bullets (no sections) | complete |
| Required pattern floors | all met | **9 shortfalls** (`因/遂/及/坐`; `何為/無{mo}`; `應`; `耳/數`) | all met |
| Independent review | **8 BLOCKER + 31 MINOR** (1 blocker was Checker's own OC error on `江 krōng`), then 0 / 0 after 1 revision round + 7 Neon final-check edits (`WAVE1_CH01_06_APPROVED`) | not audited as finished chapter | **6 BLOCKER + 30 MINOR** (quote imbalance ×2, `弗敢誇空言`, `句 krō`, Ch. 12 SVG `熔/rā`, Ch. 7→8 timeline), then 0 / 0 in Round 2 (`WAVE2_CH07_12_APPROVED`) |

---

## 2. Qualitative Breakdown: Did the Issues Differ? Yes, Sharply

### Neon (pure-Hanzi draft) — first-order compliance & linguistic encoding
- **Weaknesses when drafting un-linted plain Hanzi:**
  - Treated the task as a story/outline draft: no DSL (`{oc}`, `[[...]]`, `⚠️`), no required appendix/exercise sections.
  - **349** untagged `poyin` (~29% would silently render wrong default readings).
  - **8** lexicon-missing characters (`瞪, 熔, 冷, 噗, 哧, 怎, 麼, 哪`).
  - **5 / 6** chapters below minimum character length.
  - **11** premature grammar groups (some left as literal draft notes such as `（不用『豈』……）`), **9** target-pattern shortfalls, and **29 / 29** required false-friend glosses omitted.
- **Strengths:**
  - Rich Ørberg story arcs, distinct character voices, lively dialogue, and authentic fables.
  - Accurate Old Chinese rhyme designs (`歌/元` in Ch. 8, `輯/侵` in Ch. 12).
  - New SVG illustration design and covers.
  - Strong OC / semantic arbitration in final read-through (caught Checker's `江 krōng` error and 7 subtle Wave 1 items after automated approval).

### DeepSeek-only / DeepSeek-edit — second-order judgment behind a clean machine surface
- **Weaknesses (regex-green, yet semantically or pedagogically wrong):**
  - Phonology / OC: 甲/乙類 misclassification (`王 Gwang`), contextual `poyin` / polyphone slips (`明分`, `近 gər'`, `句 krō`).
  - Silent syntax & pedagogy: unregexed premature formulas (`非不`, `可謂`, `原來`, `X然`, `弗` + explicit object / place).
  - Unglossed modern false friends & idioms (~14+ across Waves 1–2): `法術, 聞, 完, 慢, 厚, 偏, 恃, 齊, 由, 延, 利, 歸, 案, 忽, 肆, 不二價, 善賈, 知足, 故事, 既而`.
  - Late gloss placement (`然`, `怠`).
  - Continuity / quote / exercise integrity: `堂/庭` contradiction, book-ownership `此/彼/其` ambiguity, Ch. 7→8 double return & shoe-trial logic, unclosed quotes, exercise quote/attribution mismatches, cryptic exercise prompts, and SVG `←` / OC mismatches.
- **Strengths:**
  - Fast, zero-error DSL & linter compliance, `poyin` tagging, structured appendices, exercise formatting, mechanical QA, and deterministic revision passes.

### Neither model is sole authority on OC facts
- In Wave 1, the DeepSeek Checker raised **1 false BLOCKER** on `江 krōng` (`*kˤroŋ`, Type A with macron `ō`), corrected by Neon.
- In Wave 2, Neon's own Ch. 12 SVG initially contained `熔` (missing from lexicon; narrative uses `鎔 Grong`) and `rā` (belongs to `盧/爐`), caught by the DeepSeek Checker.

> **Takeaway:** Neon produced **more issues by volume** (mechanical/structural) when not drafting in DSL; DeepSeek produced **fewer, subtler, more expensive-to-catch editorial errors** behind a green gate. Neither alone matches the two-model pipeline.

---

## 3. Five-Point Recommendation (Implemented in `docs/WAVE_WORKFLOW.md`)

1. **Neon = Classical / story architect + OC arbiter, drafting directly in chapter DSL** — must pass `validate_chapter.py --narrative-only` and `audit_grammar.py --narrative-only` (exit 0) before handoff, so DeepSeek never wastes effort guessing 349 tags.
2. **DeepSeek = DSL-compliant appendix/exercise author, compiler/builder, mechanical QA, and deterministic reviser** — treats Neon's vetted narrative as read-only during Stage 3.
3. **Cross-model review backed by deterministic semantic/structural lint** — `audit_grammar.py --polyphones --semantic` catches unregexed formulas, `弗` explicit-object violations, quote imbalances, `{oc}` brace leaks, late glosses, 甲/乙類 mismatches, unattested `諧聲族` chars, SVG errors, and cryptic exercise prompts before model review.
4. **Evidence-based verification protocol** — every Checker OC objection must cite `query_lexicon.py` or `raw_baxtersagart.tsv`; Neon arbitrates Stage 4b and locks one unambiguous fix list; Tier 2 (Ch. 13–26) checks tapered ruby (`12%–55%`, auto-ruby on non-default `poyin`, `{^}`/`{oc}!` on teaching defaults & rhymes); Tier 3 (Ch. 27–30 unadapted *Han Feizi*) budgets two review rounds.
5. **Do not revert to a single-model pipeline** — the complementary two-model workflow beats either model alone on every measured dimension.

---

## 4. Pan-Sinosphere Exercise Redesign Trial (Ch. 7–11): DeepSeek Flash Evaluation

### Context & Automated Surface
- Neon rewrote Ch. 1–6 `## 《習題》` (`302393c`) to the pan-Sinosphere Ørberg/SLA format (Kanbun-neutral rubrics, fresh `### 餘話` colloquia, multi-`pòyīn` `擇音`, phonological `辨異`, `辨是非`, `辨義`, spaced `溫故`, and syllabus-gated 雅言問答).
- DeepSeek (`deepseek/deepseek-flash`, `ctx_41321042c501`) trialed `## 《習題》` for Ch. 7–11 (`chapters/src/ch07.md`–`ch11.md`).
- **Automated surface (all green):** `validate_chapter.py` 30/30 PASS, `audit_grammar.py` 0 errors / 0 warnings, `build_book.py` exit 0, `verify_outputs.py` 6/6 PASS, pre-`《習題》` text byte-identical, 0 banned Mandarin/exam strings, 0 `{oc}` brace leaks, and 0 premature `←` in Ch. 7–10.

### Concrete Defects Behind the Green Gates

1. **Unsolvable phonology drill**
   - `Ch. 8 辨韻 2.1.3`: `〔他 hlāj・山 sngrar・歎 hnār・賣 mrājs〕` asks for 1 odd-one-out between 歌部 (`-āj`) and 元部 (`-ar/-ār`), but contains **2 歌部** (`他`, `賣`) and **2 元部** (`山`, `歎`) — no single answer exists.

2. **Classical Chinese grammar, logic & continuity breakdowns in `### 餘話` & drills**
   - `Ch. 8 餘話`: `汝寧信己頭之度，無自欺也！` omits a rhetorical question particle (`乎`/`哉`), inverting Old Servant's criticism into *"you should rather trust your own head's measure."*
   - `Ch. 9 餘話`: Intransitive `復` used transitively (`四人乃復家`, should be `反家` / `復於家`), plus a self-contradictory moral — Old Servant warns `不可泥也`, the fisherman ignores him with `昨歲此池多魚，今日復試之` yet catches fish, the pole-sitter vanishes after line 2, and Zhongyou ends with `此與守株者何異？`, rhetorically equating the diligent fisherman with the stump-watcher.
   - `Ch. 7 餘話` & `擇音 1.4`: Merchant addresses young girl 季女 as `君` (`君既買布`) when 伯明 bought the cloth; awkward military/formal `行列甚整` for a family of four walking to market.
   - `Ch. 11 擇音 1.2`: Modern/medieval disyllable `應當` instead of Classical `應` / `當`.
   - `Ch. 9 習題甲 3.2.3`: `老僕守株` (out-of-character; Old Servant never guarded a stump).

3. **Ungated premature syntax & vocabulary** (since `audit_grammar.py` only scans narrative)
   - `Ch. 11 餘話` & `習題丙 Q5`: Premature **Ch. 17** `以…為…` (`以實器為重`, `以何事為重`) and **Ch. 22** `諾`.
   - `Ch. 10 習題丙 Q1`: Off-syllabus `以是觀之` / `何者為重`.

4. **Broken Markdown / EPUB XHTML rendering across all 5 chapters (11+ lines)**
   - Wrapped whole `辨是非` and `溫故` sentences in outer backticks while also backticking inner OC readings (e.g. `` `「野兔不復見也」之「見」＝看見，讀 `kēns`。` ``).
   - Compiled EPUB XHTML (`yayan_zitong_vol1_ch1-30_preview.epub`) splits `<code>` tags mid-sentence (`<code>...讀 </code>kēns<code>。</code>`) and renders normal prose items as monospace code blocks.

5. **Pedagogical / SLA complexity weaknesses**
   - **Redundant `辨是非` + `辨義`**: Across Ch. 8–11, tested the same 3–4 lexical false friends back-to-back (`反`, `釋`, `泥`, `是以`, `徒`, `替`, `或`, `陷`, `有司`) instead of using `辨是非` for text/argument comprehension and `辨義` for lexical traps.
   - **Copy-pasted `溫故`**: Reused Neon's exact Ch. 5/6 sentences verbatim across multiple chapters (`明王好好政，民惡惡法` in Ch. 7 & 8; `夫一夫無分` in Ch. 8 & 11; `既買陶盆，遂東行` in Ch. 7 & 9).
   - **Ambiguous transformation prompts**: `Ch. 8 習題甲 3.4–3.5` listed 4 example patterns (`V之以N`, `何以`, `何為`, `何不`) then bare sentences (`汝先作冠 → ＿＿＿＿`) matching both `何為` and `何不`; `Ch. 7` & `Ch. 9 溫故` omitted target pattern labels entirely.
   - **Mechanical busywork & Kanbun friction**: `Ch. 11 配聲 2.1` merely had learners write `工` 3× and `各` 4× in sequence; `Ch. 11 配聲 2.2.5` (`流音聲母（本讀）`) weakly separated `落 rāk` from `路 rāks`; `Ch. 10 辨是非 1.2` marked `「是以」＝用此` as `×`, clashing with literal Kanbun reading (`ここをもって`).

### Pattern & Next Benchmark
This reinforces the Waves 1–2 finding: DeepSeek passes mechanical gates cleanly while introducing subtle semantic, logical, phonology, and rendering errors once tasks require higher Classical complexity and non-redundant SLA design.

**Next benchmark:** Let **Gemini Helium** revise Ch. 7–11 `## 《習題》` directly to evaluate whether Helium maintains Classical prose coherence, accurate phonology drills, clean EPUB formatting, and genuine SLA complexity progression.

---

## 5. Gemini Helium Revision Benchmark (Ch. 7–11): DeepSeek vs. Helium

### Scope & Outcome
- **Model tested:** `Gemini Helium (High)` revising DeepSeek's Ch. 7–11 `## 《習題》` sections (`chapters/src/ch07.md`–`ch11.md`) while keeping pre-`《習題》` text byte-identical.
- **Automated surface (all green):** `validate_chapter.py` 30/30 PASS, `audit_grammar.py --max-ch 30 --polyphones --semantic` 0 errors / 0 warnings, `build_book.py --max-ch 30` exit 0, `verify_outputs.py --max-ch 30` 6/6 PASS, 0 future-particle violations in `## 《習題》`, 0 invalid OC readings, 0 missing lexicon chars, and 0 banned Mandarin/cryptic strings.

### Key Improvements Over DeepSeek Flash
1. **Proactive gating discipline:** Beyond fixing DeepSeek's Ch. 11 premature `以…為…` (Ch. 17) and `諾` (Ch. 22), Helium independently caught and removed Ch. 7 premature `獨`/`復`/`未` and cryptic `何在`, Ch. 8 premature `所` in rubrics, Ch. 10 `為「之所以…」` regex collision with Ch. 24 `為…所`, and Ch. 11 `-ks` English-check collision.
2. **Coherent Classical prose & argumentation:** Rewrote Ch. 7 `餘話` (natural speaker/addressee, no longer calling 季女 `君`), Ch. 8 `餘話` (`汝寧信己頭之死度，而不問母乎！無自欺也！`), Ch. 9 `餘話` (coherent two-fisherman arc with grammatical `反家`), and Ch. 11 `餘話`/`擇音` (`然！吾當務實器，不敢復空譽也` + authentic Classical `應` vs `當`).
3. **Zero phonology or EPUB defects:** All 16 `辨異`/`辨韻` quartets (plus 2 Ch. 8 rhyme-choice pools) verified strictly 3-vs-1 against `master_lexicon.json`; zero outer/nested backticks and zero broken `<code>` splits in `yayan_zitong_vol1_ch1-30_preview.epub` (`OEBPS/ch07.xhtml`–`ch11.xhtml`).
4. **Genuine SLA quality:** De-duplicated `辨是非` (narrative/argument comprehension) vs `辨義` (lexical traps), wrote fresh non-cloned `溫故` sentences across Ch. 7–11, disambiguated every transformation prompt with single-target labels, upgraded Ch. 11 `配聲` to mixed-order cross-family classification (`路・江・客・鴻・落・攻・格`) and cleanly disambiguated `辨特徵` (`清不送氣`, `無 -s 尾（-k 塞音尾）`, `帶 -s 後綴`), and replaced Kanbun-hostile `「是以」＝用此` with a clean `所以` false-friend trap.

### Minor Non-Blocking Polish Notes (2)
1. `Ch. 9 餘話`: `荷魚而歸` uses `荷` ("shoulder-carry") slightly playfully for fish.
2. `Ch. 11 配聲`: `鴻 gōng ← ＿＿` can validly accept either `工 kōng` or `江 krōng` per the chapter's own table note (`從江得聲，江從工得聲`).

### Conclusion & Workflow Decision
Helium demonstrates strong Classical coherence, phonology rigor, and SLA progression — suitable for directly authoring Ch. 12–30 `## 《習題》` in waves (Ch. 12–16, 17–21, 22–26, 27–30) with Neon spot-checking each wave.
