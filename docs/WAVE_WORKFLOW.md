# 《雅言自通》卷一　五階段波次編纂流程（Ch. 13–30）

> 依據 Wave 1（DeepSeek 獨寫獨審）與 Wave 2（Neon 純漢字初稿→DeepSeek 補標）實測數據訂立。核心原則：**每項工作交給最適合的模型，跨階段交接必過 Python 確定性門禁，絕不移交未過檢之草稿。**
>
> 實測對照數據與分析詳見：[MODEL_COMPARISON_NOTES.md](MODEL_COMPARISON_NOTES.md)。

---

## 一、五階段標準流程（每波次通用）

| 階段 | 負責 | 範圍與產出 | 硬性交接門禁（退出碼必須為 0） |
| :--- | :--- | :--- | :--- |
| **1. 規格與素材** | **Neon** | 補齊 `data/grammar_syllabus.json`（`required_patterns`、`required_false_friends`、諧聲族、押韻設計經 `query_lexicon.py` 驗音）；鎖定先秦原典段落；新增／更新 `scripts/generate_svgs.py` 並重新產生 SVG。 | `grammar_syllabus.json` JSON 合法；SVG 零 `←`（Ch. 1–10）、零缺字、零非法 OC。 |
| **2. DSL 原生正文** | **Neon** | 直接以章節 DSL 撰寫 `# 課名` 與正文（必標 `{oc}`、Tier 2/3 之 `{oc}!`／`{^}`、`[[oc ← 本字 oc]]`、首見 `（⚠️ ...）`、SVG 引用行）＋五條以內諧聲族／形態要點備註。**禁留草稿註語，不撰附錄與習題。** | `python3 scripts/validate_chapter.py --narrative-only chapters/src/chXX.md` 與 `python3 scripts/audit_grammar.py --narrative-only chapters/src/chXX.md` **均 exit 0**（0 缺標、0 搶跑語法、0 缺字表字、字數／重複度／注音率達標）。 |
| **3. 附錄、習題與編譯** | **DeepSeek** | 視 Neon 正文為**唯讀**（發現疑誤只列報、不擅改文句）。依正文編寫 `## 《虛詞與句式》`、`## 《音韻與形態》`（每個 OC 必經 `query_lexicon.py` 核實）、`## 《習題》`（甲／乙／丙，引句逐字對照正文，題幹平實白話）。編譯並建置預覽 EPUB。 | `validate_chapter.py --all --max-ch N`、`audit_grammar.py --max-ch N --polyphones --semantic`、`build_book.py --max-ch N`、`verify_outputs.py --max-ch N` **全部 exit 0（0 errors, 0 warnings）**。 |
| **4a. 獨立審核** | **DeepSeek**（新 worker） | 讀取章節、`--semantic` 審核表、字表與原典：核對正文↔附錄↔習題一致、跨課連續性、Tier 2/3 注音覆蓋、SVG 標籤與習題可答性。**硬規定：凡提出上古音異議，必附 `query_lexicon.py` 或 `raw_baxtersagart.tsv` 證據。** 輸出 `reviews/v2_wave<K>_review_chXX_YY.md`。 | 產出結構化 `BLOCKER`／`MINOR` 報告。 |
| **4b. 語義與音韻終審** | **Neon** | 覆核正文、DeepSeek 報告與 `--semantic` 破音語境表；駁回錯誤 OC 指控，揪出隱性文言／假朋友／破音語境誤讀，鎖定唯一一份**必改清單**。 | 定稿必改清單（無歧義）。 |
| **5. 修訂與簽核入庫** | **DeepSeek** | 一次套用鎖定清單，重跑四支腳本，在審核報告補上 Round 2 覆核紀錄並更新 `FINAL_STATUS: WAVE<K>_CHXX_YY_APPROVED`，重建 `.md` 與 `.epub`，`git commit` 封版該波次。 | 全部驗證 exit 0；`git diff` 確認前波次章節未被誤改；完成波次 commit。 |

---

## 二、三層注音（Staged OC Taper）撰寫規則

- **Tier 1（第 1–12 課）**：`100.0%` 全字頂上注音。
  - 第 1–10 課 `allow_xiesheng: false`：正文 `[[...]]`、附錄與 SVG **零 `←`**，零「諧聲族／從某得聲」。
  - 第 11–12 課 `allow_xiesheng: true`：正式導入 `[[oc ← 本字 oc]]` 與 `### 一、本課諧聲族`（表列每字必於正文實見）。
- **Tier 2（第 13–26 課）**：注音率硬性門禁 **`12%–55%`**。`validate_chapter.py` 遇下列任一條件即發出 `<ruby>`：
  1. 本課新字（未見於前課）之首二見；
  2. 顯式標記強制注音：`{oc}!`、`{^}`、`{oc^}` 或緊接 `[[...]]`；
  3. **非預設讀音之 `poyin` 破音字**（例如 `王{Gwangs}`、`女{na'}`、`為{Gwrajs}`）**自動補注 `<ruby>`**。
  - **重要**：凡屬**預設讀音但為本課教學對比焦點**之字，以及**《詩經》或古歌韻腳**，撰稿時必加 `{^}` 或 `{oc}!`。
- **Tier 3（第 27–30 課）**：注音率硬性門禁 **`5%–28%`**。僅在顯式標記 `{oc}!`、`{^}`、`{oc^}` 或緊接 `[[...]]` 處發出 `<ruby>`。

---

## 三、第 13–30 課波次排程

| 波次 | 課次 | 卷部／階段 | 關鍵新增語法與注意事項 |
| :--- | :--- | :--- | :--- |
| Wave 1 | Ch. 1–6 | 第一部（已完成） | 判斷／疑問／代詞／清濁／`-s`／`夫然固誠`，`WAVE1_CH01_06_APPROVED`。 |
| Wave 2 | Ch. 7–12 | 第一部終＋諧聲啟（已完成） | `既乃因遂及`、`何以/無{mo}`、`者所復方將`、`所以/是以`、諧聲族與 `弗`／`耳焉安`，`WAVE2_CH07_12_APPROVED`。 |
| **Wave 3** | **Ch. 13–16** | 第二部（Tier 2 起始） | **4 課校正波次**：使動、`未／且／使／令／嘗／獨／何自／何其`、`其` 語氣與主謂 `之`。藉此校正 Tier 2 `{oc}!` 注音密度。 |
| **Wave 4** | **Ch. 17–20** | 第二部完成 | `以為／以…為…`、`輒`、`所謂`、`蓋／苟／斯／適`；**Ch. 19 首見《詩經・桃夭》**，所有韻腳必標 `{^}` 並經 `query_lexicon.py` 驗韻。 |
| **Wave 5** | **Ch. 21–26** | 第三部（修辭被動與詩選） | `然則`、`況…乎`、`凡…者`、`為…所` 被動、`奚／孰`、`豈`、`然後`、`若夫／且夫／爰`；Ch. 26《詩經・碩鼠》。高密度代詞與破音（`女{na'}`、`服`、`間`、`貫`、`適`）。 |
| **Wave 6** | **Ch. 27–30** | 第四部（Tier 3 原典直讀） | 未刪改《韓非子》原典（底本：`data/hanfeizi_sources_ch08_14.md` 與 `archive/v1/chapters/src/ch13–14.md`）。Stage 2 改為核對原典無誤、篩選 `5%–28%` 極簡注音、`⚠️` 提示與導讀韻語。**預算兩輪審核。** |

---

## 四、標準工具命令

```bash
# Stage 2（Neon 正文單獨驗證，不寫 compiled JSON）
python3 scripts/validate_chapter.py --narrative-only chapters/src/ch13.md
python3 scripts/audit_grammar.py --narrative-only chapters/src/ch13.md

# Stage 3 / 5（全量驗證＋語義審查表＋建置＋端對端驗收）
python3 scripts/validate_chapter.py --all --max-ch 16
python3 scripts/audit_grammar.py --max-ch 16 --polyphones --semantic
python3 scripts/build_book.py --max-ch 16
python3 scripts/verify_outputs.py --max-ch 16

# 音韻查詢與 SVG 重生
python3 scripts/query_lexicon.py 桃夭灼華
python3 scripts/generate_svgs.py
```

---

## 五、Orca Worker 派工範本

### Stage 2（Neon 正文撰寫）
```text
依 docs/WAVE_WORKFLOW.md 執行 Wave <K>（Ch. <A>–<B>）Stage 2。
讀取 data/grammar_syllabus.json（Ch. <A>–<B>）與必要原典，直接以 DSL 撰寫 chapters/src/chXX.md 的 # 標題與正文（不寫附錄／習題，末尾可附 5 行以內諧聲族／形態要點）。
所有破音與韻腳經 query_lexicon.py 核對；Tier 2 教學預設讀音與詩歌韻腳加 {^}／{oc}!。
交接前必跑 validate_chapter.py --narrative-only 與 audit_grammar.py --narrative-only，全部 exit 0 後回報字數、注音率與要點。
```

### Stage 3（DeepSeek 附錄與建置）
```text
依 docs/WAVE_WORKFLOW.md 執行 Wave <K>（Ch. <A>–<B>）Stage 3。
Neon 正文為唯讀（疑誤只列報不改文句）。依正文補寫《虛詞與句式》、《音韻與形態》（含諧聲族表，OC 全經 query_lexicon.py 驗證）、《習題》（甲／乙／丙，引句逐字對照正文）。
執行 validate_chapter.py --all --max-ch <B>、audit_grammar.py --max-ch <B> --polyphones --semantic、build_book.py --max-ch <B>、verify_outputs.py --max-ch <B>（審核簽核前可暫核其餘項），確認 0 errors／0 warnings 後回報指標表與任何正文疑點。
```

### Stage 4a（DeepSeek 獨立審核）
```text
依 docs/WAVE_WORKFLOW.md 執行 Wave <K>（Ch. <A>–<B>）Stage 4a 獨立審核（不可改寫章節）。
對照 audit_grammar.py --max-ch <B> --polyphones --semantic 輸出、data/grammar_syllabus.json、master_lexicon.json 與 SVG，檢查：語境破音、弗律、引號平衡、首見 ⚠️、正文↔附錄↔習題對齊、跨課連續性、Tier 注音覆蓋。
凡提 OC 異議必附 query_lexicon.py 或 raw_baxtersagart.tsv 證據。
寫入 reviews/v2_wave<K>_review_ch<A>_<B>.md（含 BLOCKER／MINOR 清單），結尾標示 NEEDS_REVISION 或 APPROVED。
```

### Stage 5（DeepSeek 鎖定修訂與封版）
```text
依 docs/WAVE_WORKFLOW.md 執行 Wave <K>（Ch. <A>–<B>）Stage 5。
只套用 reviews/v2_wave<K>_review_ch<A>_<B>.md 中 Neon 鎖定之必改清單（不更動前波次章節）。
補寫 Round 2 覆核紀錄並設 FINAL_STATUS: WAVE<K>_CH<A>_<B>_APPROVED。
重跑 validate_chapter.py --all --max-ch <B>、audit_grammar.py --max-ch <B> --polyphones --semantic、build_book.py --max-ch <B>、verify_outputs.py --max-ch <B> 均須 exit 0，確認 git diff 無誤後提交本波次 commit（勿 push）。
```
