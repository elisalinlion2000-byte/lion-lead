# LION LEAD 導領 APP 流程模擬器

雄獅旅遊 導領平台（iPad 領隊 APP）之「出團前 → 帶團中」可點擊靜態原型 / 流程模擬器，供同仁與 IT 展示討論。

線上版（GitHub Pages）：https://elisalinlion2000-byte.github.io/lion-lead/

## 每個功能的獨立連結

- 功能目錄：https://elisalinlion2000-byte.github.io/lion-lead/links.html（可搜尋、一鍵複製連結）
- 網址格式：`…/lion-lead/#畫面名稱`，例如 `#PreTour`（出團前）、`#Daily1`（日報表）、`#Consent`（同意書）、`#Roster`（團體大表）
- 直接開帶團中類的連結（日報表、同意書、點名…）會自動把模擬狀態調成「出發前1天18:00 之後」，開交班類連結會調成「已簽約、產品部完成」，打開就看得到該畫面
- 站內換頁時網址會跟著變，手機的「上一頁」也能用

## 內容結構

- `scratch/sim_shell.html` — 模擬器外殼與狀態機（導覽、交班流程、各彈窗）
- `scratch/gen_pretour.py` — 產生各畫面（出團前 / 回團後 / 分房表 / 團體大表…）
- `scratch/convert.py` — 組裝所有畫面成單一 `sim/index.html`
- `project/*.dc.html` — 各靜態畫面原稿
- `assets/` — logo、啟動圖等素材
- `sim/index.html`、`index.html` — **已編譯好的成品**（GitHub Pages 發佈根目錄的 `index.html`；`links.html` 為功能目錄，同樣由 convert.py 產生）

## 本機重新編譯

```bash
python3 scratch/gen_pretour.py
python3 scratch/convert.py
# 產出：sim/index.html、index.html、links.html（功能目錄清單在 convert.py 的 GROUPS）
```

本機預覽：用瀏覽器開啟 `sim/index.html` 即可。

## 部署到 Render（靜態網站）

1. 將本專案推上 GitHub。
2. 到 Render → New → **Static Site**，連結此 GitHub repo。
3. 設定：
   - **Build Command**：留空（已內建編譯好的 `sim/`）
   - **Publish Directory**：`sim`
4. Create Static Site，等待部署完成，即可取得 `https://<service>.onrender.com`。

> 本 repo 已附 `render.yaml`，若用 Render Blueprint（New → Blueprint）連結 repo，會自動套用上述設定。

日後若修改畫面：重新執行上面的編譯指令、commit `sim/index.html` 後 push，Render 會自動重新部署。
