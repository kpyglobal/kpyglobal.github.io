# kristenyang.com：上線與修改說明

這個網站是**純 HTML**，每一頁都是一個獨立的 .html 檔，不需要任何模板或程式。

## 檔案在哪裡

| 檔案 | 是什麼 |
|---|---|
| `index.html` | 英文首頁（關於我） |
| `research.html` | 英文研究頁 |
| `teaching.html` | 英文教學頁 |
| `publications.html` | 英文發表著作 |
| `talks.html` | 英文演講與海報 |
| `cv.html` | 英文履歷 |
| `zh/` 資料夾 | 以上六頁的中文版（檔名一樣） |
| `style.css` | 全站顏色和字體（改這裡，每一頁都會一起變） |
| `images/profile.jpg` | 大頭照 |
| `files/CV_Yang.pdf` | 完整履歷 PDF（**請自己放進去**，建議用拿掉電話號碼的版本） |
| `CNAME` | 告訴 GitHub 你的網域是 kristenyang.com，不要刪 |

## 怎麼修改

1. 用文字編輯器打開 .html 檔（Mac 可以用 VS Code，免費）
2. 找 `<main class="content">` 和 `</main>` 之間的內容。網頁上看到的文字都在這裡
3. 檔案裡有中文註解（`<!-- ... -->`）標出每一段是什麼
4. **左側欄**（照片、信箱、連結）每一頁都有一份。改了左側欄，記得 12 頁都要改（英文 6 頁＋中文 6 頁）
5. **換顏色**：打開 `style.css`，改最上面 `:root` 裡的色碼

常用格式：
- 粗體：`<b>文字</b>`
- 斜體：`<i>文字</i>`
- 連結：`<a href="網址">文字</a>`
- 新增一個條列項目：在 `<ul>` 裡加一行 `<li>內容</li>`

## 上線步驟

### 1. 建立 repository
登入 GitHub → 右上角「+」→ **New repository**
- Repository name：`你的帳號.github.io`
- 選 **Public** → Create repository

### 2. 上傳檔案
在新的 repository 頁面按 **uploading an existing file**，把這個資料夾裡**所有東西**（包括 `zh`、`images` 資料夾）拖進去 → Commit changes。

> `.nojekyll` 是隱藏檔，Mac 預設看不到。在 Finder 按 `Cmd + Shift + .` 就會顯示，一起拖進去。

### 3. 開啟 GitHub Pages
Settings → Pages → Source 選 **Deploy from a branch** → Branch 選 `main`、資料夾選 `/ (root)` → Save。
幾分鐘後打開 `https://你的帳號.github.io`，就能看到網站。

### 4. 接上 kristenyang.com
**在 Squarespace：** Domains → kristenyang.com → DNS Settings，新增以下紀錄：

| Type | Host | Data |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | 你的帳號.github.io |

- 如果有 Squarespace 預設的停放頁 A 紀錄，要刪掉
- ⚠️ **不要動 MX 紀錄或 Google Workspace 相關紀錄**，不然 kpy@kristenyang.com 會收不到信

**回到 GitHub：** Settings → Pages → Custom domain 填 `kristenyang.com` → Save。DNS 生效需要幾分鐘到 24 小時，生效後勾選 **Enforce HTTPS**。

### 以後更新
在 GitHub 上點開檔案 → 鉛筆圖示編輯 → Commit changes。1–2 分鐘後網站就會更新。

## 上線前請確認
- [ ] 每一頁左側欄的 GitHub、LinkedIn 網址（目前是暫時的佔位文字）
- [ ] 中文頁面裡輔仁大學的課程中文名稱，以及國科會、國衛院計畫的中文名稱，是否是正式名稱
- [ ] 把 `files/CV_Yang.pdf` 放進去（建議拿掉電話號碼）
