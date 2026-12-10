# LION LEAD 導領 APP 流程模擬器

雄獅旅遊 導領平台（iPad 領隊 APP）之「出團前 → 帶團中」可點擊靜態原型 / 流程模擬器，供同仁與 IT 展示討論。

線上版（GitHub Pages）：網址已改，不公開列出（舊網址 `/lion-lead/` 與 `/lion-lead/sim/` 只顯示「工作坊任務已結束」）。

## 工作坊任務連結（各一個 QR code）— 已關閉（連結顯示「工作坊任務已結束」；要重開把 `TASKS_ON` 改成 true）

| 任務 | 連結 | 起點 |
|---|---|---|
| ① 線上交班 | `…/lion-lead/#task1` | 出團前（26SKD01BRD-T 可線上交班） |
| ② 分房表操作 | `…/lion-lead/#task2` | 帶團中團卡 |
| ③ 團體大表 | `…/lion-lead/#task3` | 帶團中團卡 |
| ④ 功能複習 | `…/lion-lead/#task4` | 出團前（已交班、已進入帶團中，用下方選單切換） |

任務模式不顯示頂端控制列；掃碼先出現任務說明卡，步驟只當提醒、學員不用自己打勾，清單維持 1、2、3 編號；系統在背景追蹤進度，右下角按鈕顯示完成數，全部完成跳出完成卡，右下角按鈕可隨時叫出清單，「重新開始」會回到任務起點。
任務內容在 `scratch/sim_shell.html` 的 `TASKS`。

## 內容結構

- `scratch/sim_shell.html` — 模擬器外殼與狀態機（導覽、交班流程、各彈窗）
- `scratch/gen_pretour.py` — 產生各畫面（出團前 / 回團後 / 分房表 / 團體大表…）
- `scratch/convert.py` — 組裝所有畫面成單一 index.html（輸出資料夾見檔內）
- `project/*.dc.html` — 各靜態畫面原稿
- `assets/` — logo、啟動圖等素材
- `index.html`、`sim/index.html` — 「工作坊任務已結束」頁（勿用編譯結果覆蓋）
- 編譯好的成品輸出位置見 `scratch/convert.py`

## 本機重新編譯

```bash
python3 scratch/gen_pretour.py
python3 scratch/convert.py
# 產出位置見 scratch/convert.py
```

本機預覽：用瀏覽器開啟 convert.py 產出的 index.html 即可。

## 部署到 Render（靜態網站）

1. 將本專案推上 GitHub。
2. 到 Render → New → **Static Site**，連結此 GitHub repo。
3. 設定：
   - **Build Command**：留空（目前 `sim/` 為「工作坊任務已結束」頁）
   - **Publish Directory**：`sim`
4. Create Static Site，等待部署完成，即可取得 `https://<service>.onrender.com`。

> 本 repo 已附 `render.yaml`，若用 Render Blueprint（New → Blueprint）連結 repo，會自動套用上述設定。

日後若修改畫面：重新執行上面的編譯指令、commit 產出的 index.html 後 push，Render 會自動重新部署。
