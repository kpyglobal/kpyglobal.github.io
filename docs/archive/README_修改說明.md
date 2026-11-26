# kristenyang.com 網站（第三版）

Plain HTML, no build step. English only; each page is one file.

- 改內容：打開 .html，找 `<main id="main">` 到 `</main>` 之間的文字
- 改顏色：`site.css` 最上面 `:root` 的色碼
- 改導覽列：每頁的 `<header class="site-header">` 一整段，12 頁都要改
- 填 GitHub / LinkedIn 網址：在每頁找 `class="icons"`，加一行 `<li><a href="網址">…</a></li>`
- `files/CV_Yang.pdf` 是拿掉電話號碼的完整 CV；更新 CV 時直接換掉這個檔案
- `.nojekyll`、`CNAME`（kristenyang.com）不要刪
