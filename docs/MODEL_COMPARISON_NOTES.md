# Neon vs. DeepSeek Empirical Comparison Notes (Waves 1–2)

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
