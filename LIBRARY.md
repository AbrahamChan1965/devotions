# 名著書架目錄（LIBRARY）

> 牧師指定：凡寫作引用或化用屬靈名著，Claude、Muse、Doggy 一律先到書架取原文，不憑記憶、不憑二手轉述。
> 書架就在 Google Drive「Gemini Gems」資料夾（牧師的帳號）。Claude、Muse、Doggy 都直接到 Drive 讀，不另外搬倉、不複製副本，免得版本分岔。這份目錄只記哪一本在哪裡、哪一欄可以引；JSON 本身不放進這個公開倉。
> 大檔（胡克 5–8MB、《懺悔錄》2.5MB）一次讀不完時，按卷、章或段號只取需要的那一節，不要讓工具自動摘要。
> 版本：2026-12-06，Claude 依 Drive 實檔抽查後編成。

## 一、最重要的一條：分清「原文欄」與「分析欄」

這些 JSON 多數是 AI 協助整理的。每一份裡面混著兩種東西：

- **原文欄**：作者寫的字（或公有領域譯本的字）。**只有這一欄可以引用，可以化用。**
- **分析欄**：AI 寫的摘要、論點、神學原子、輔導應用、比較說明。欄名多半是 `theological_atoms`、`core_thesis`、`logic_chain`、`interpretation`、`counseling_application`、`counseling_clinical_application`、`dialectical_arguments`、`philosophical_analysis`、`theological_analysis`、`comparison_note`、`synthesis_tag`、`decision_archetypes`、`lesson`、`themes`、`summary_scope`、`validity_note`。
  **分析欄只能當地圖**，用來找到該讀哪一章哪一段。不可當引文，不可寫成「某某說」，也不可化成句子放進靈修。

一句話：**分析欄告訴你去哪裡找，原文欄才是你能用的。**

## 二、書架上有甚麼

| 書 | Drive 檔案 | 原文欄 | 引用時寫 | 注意 |
|---|---|---|---|---|
| 奧古斯丁《懺悔錄》全書 | `Augustine GEM/confessiones_complete.json`（[開啟](https://drive.google.com/file/d/1HmVVhLnNObLOj9ycUDWvTXbusmoOVwMk/view)） | `books[].chapters[].latin_text.text`（拉丁文）；`english_translation.primary.text`（Pusey 譯，公有領域） | 《懺悔錄》卷.章.節，例 I.i.1 | 只引 Pusey；檔中提到的 Chadwick 譯本有版權，不引 |
| 奧古斯丁《懺悔錄》卷一 | `Augustine GEM/book01_complete.json` 等（[開啟](https://drive.google.com/file/d/1MfkcTq6UQ4wDH9_pkabhXO77lNgGU0QA/view)） | 同上 | 同上 | 與全書檔重疊，以全書檔為準 |
| 奧古斯丁《論三位一體》卷一至十五 | `Augustine GEM/augustine_de_trin_bk01to15_archive.json`（[開啟](https://drive.google.com/file/d/12sIj5gk7gJ-7SCPi9HgqGV8LK5qdZndx/view)） | `nodes[].full_text`（NPNF，Haddan 譯，1873） | 《論三位一體》卷.章.段 | `dialectical_arguments`、`intertextual_layer` 是分析欄 |
| 胡克《著作集》三卷 | `Richard Hooker/hooker_vol1–3_structured.json` | `paragraphs[].text`；`pages[].raw_text` | 卷、書、章、節（照 Keble 1888 版） | OCR 而來，引用前對照該頁掃描 |
| 歐文《論聖靈》 | `…/pneumatologia_master.json`、`pneumatologia_index.json`、`ch01–05.json` | **沒有原文欄** | — | 全檔是分析。只能用來找章節；引用前必須讀原著（Goold 版），書架尚未收原文 |
| 歐文《與神相交》 | `…/communion_with_god_master.json` | **沒有原文欄** | — | 同上；且只做了第一部四章 |
| 馬禮遜《回憶錄》兩卷 | `Robert Morrison GEM/Rober Morrison/morrison_memoirs_vol1–2.json` | `pages[].text`（archive.org 掃描） | 卷、頁 | OCR，引用前對照掃描頁 |
| 布拉福德《普利茅斯開拓史》 | `Puritan New England Leadership GEM/bradford_plymouth_knowledge_base.json` | `book_1.chapters[].text`、`book_2.years[].text` | 卷、章或年 | OCR 有錯字（例「ihe」）；Bradford 原本的古拼法不要改 |
| 馬瑟《日記》、《基督在美洲的偉業》兩卷 | 同資料夾 `cotton_mather_diary_…`、`magnalia_v1/v2_…` | 待抽查 | — | 用前先確認哪一欄是原文 |
| 米勒《從殖民地到行省》、清教徒領袖培育 | 同資料夾 `perry_miller_…_kb.json`、`ne_puritan_leadership_formation_kb.json` | 視為分析 | — | 米勒原書有版權，只作背景，不引 |
| 加爾文《要義》序言與卷一第 1–15 章 | 加爾文大書讀經計劃的 GitHub 倉（倉名請 Muse 補上） | 拉丁文 1559、Beveridge 1845 | 《要義》卷.章.節 | 卷三尚未入庫 |

## 三、書架上還沒有的（要用之前，先請 Muse 收進來）

本篤《會規》、依納爵《神操》、圭果二世《修士的階梯》、伯爾納《將臨期講道》、奧古斯丁《講道集》與《詩篇講論》、西伯斯《壓傷的蘆葦》、歐文原著（Goold 版）、加爾文《要義》卷三、《塔木德》。

收書規則：只收公有領域原文或公有領域譯本（CCEL、Sefaria、archive.org 等），檔頭寫明來源網址與譯本；有版權的譯本（例如潘霍華《團契生活》英譯）不收，只記書目。原文和分析分開兩個欄位，不可混在一起。

**在收進書架之前，這些書不引用、不化用。**（將臨三示範稿裡的本篤、依納爵、西伯斯、潘霍華、《塔木德》，都是 Claude 憑原典知識寫的，未經書架核對；正式上線前，要嘛收書核對，要嘛拿掉。）

## 四、引用流程（每一處都照做）

1. 在研經報告或分析欄找到可能的章節。
2. 打開書架，讀該章節的**原文欄**，讀完整段，不只讀一句。
3. 中文由我們自己從原文翻；英文用書架裡的公有領域譯本。
4. 化進句子後，在交棒留言（不是正文）附一行**書架出處**：
   `書架：confessiones_complete.json · books[1].chapters[3] · english_translation.primary · Conf. I.iii.3`
5. Muse 複核時，逐條打開書架核對。對不上的，退回。

## 五、紀錄

- 2026-12-06｜牧師：寫作引用名著，必須到 JSON 書架取原文。
- 2026-12-06｜Claude 抽查：歐文兩份 JSON 沒有原文，只有分析；AI Seminary 倉裡標為歐文「原文」的兩個檔是現代改寫，也不可引。
