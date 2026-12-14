> ## 入口提醒（每一個智能體進來先讀，最高原則）
> **工作語言、編輯語言、給講員的提示詞，一律不可出現在公開的頁面和內文裡。** 週代號（如 YearB-Advent3）、關鍵詞 A/B/C 代號、給 Muse／Codex／Claude／Doc／講員的話、待查證、檔名路徑，只能留在工作檔。細則見寫作線倉庫 `wns-deliverables-pipeline` 的 `PITFALLS.md` 第二節 7b。
>
> **出口檢查：** 推送任何頁面之前，跑
> `python3 scripts/check_public.py $(find . \( -name "*.html" -o -name "*.xml" \) -not -path "./.git/*")`
> 不通過不可推送、不可合併。GitHub 每次推送也會自動檢查。

# 聖言靈禱 · 每週靈修 (Word and Spirit · Daily Devotions)

每週一至六的靈修（中英），按教會年曆與經課表（RCL）。Live: https://devotions.wordnspirit.com

四站共用契約：見 [UNIVERSE.md](./UNIVERSE.md)（WNS Universe：devotions、sermon、music、workout 四站共用的聯動契約；改共用的東西先改那份文件）。
