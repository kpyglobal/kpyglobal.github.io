// Makes CV PDFs (English + Chinese) from the built CV pages. Needs Google Chrome. Run: npm run pdf
import { createServer } from "node:http";
import { readFileSync, existsSync, statSync } from "node:fs";
import { execFile } from "node:child_process";
import { promisify } from "node:util";
const run = promisify(execFile);
import { extname, join } from "node:path";

const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const root = join(process.cwd(), "_site");
const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".woff2": "font/woff2", ".jpg": "image/jpeg" };
const server = createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  let f = join(root, p);
  if (existsSync(f) && statSync(f).isDirectory()) f = join(f, "index.html");
  if (!existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "content-type": types[extname(f)] || "application/octet-stream" });
  res.end(readFileSync(f));
}).listen(0, async () => {
  const port = server.address().port;
  for (const [path, out] of [["/cv/", "src/files/CV_Yang.pdf"], ["/zh/cv/", "src/files/CV_Yang_zh.pdf"]]) {
    await run(CHROME, ["--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=3000",
      `--print-to-pdf=${join(process.cwd(), out)}`, `http://localhost:${port}${path}`], { timeout: 60000 });
    console.log("wrote", out);
  }
  server.close();
});
