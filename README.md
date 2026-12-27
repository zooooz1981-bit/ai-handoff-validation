# AI Handoff Validation

此 Repository 用來驗證 AI 工作交接文件是否完整、可讀取、可追蹤及可驗收。

## 目前範圍

- 驗證交接文件是否包含必要章節。
- 驗證必要章節是否有實際內容。
- 使用 Python 標準函式庫執行單元測試。
- 透過 GitHub Actions 在 Push 與 Pull Request 時自動執行檢查。

## 目錄

- `handoffs/`：交接文件測試材料。
- `scripts/validate_handoff.py`：交接文件結構驗證器。
- `tests/`：正向、反向及錯誤情境測試。
- `.github/workflows/validate.yml`：自動化測試流程。

## 本機執行

需要 Python 3.11 或更新版本。

```bash
python -m unittest discover -s tests -v
python scripts/validate_handoff.py handoffs/TEST-001.md
```

## 驗收原則

- 測試通過只代表符合目前明訂的結構規則，不代表交接內容在事實上必然正確。
- 未知事項必須明確標示，不得自行補造。
- 每次規則修改都應同步更新測試案例。
- GitHub Actions 的成功紀錄才是遠端自動化執行證據；尚未執行的流程不得標示為通過。
