// Localhost production-like static server for Lighthouse runs: brotli/gzip
// compression and long-cache headers on fingerprinted assets, short cache on
// HTML. The plain `python3 -m http.server` preview sends no compression and
// no cache headers, which measurably depresses mobile scores (see
// PERFORMANCE.md). Compressed bodies are cached in memory; restart the
// server after rebuilding the site.
//
// Usage: node scripts/perf-server.mjs [root-dir] [port]
//   defaults: public/ on http://127.0.0.1:8080
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";

const root = path.resolve(process.argv[2] || "public");
const port = Number(process.argv[3] || 8080);
const MIME = {
  ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript",
  ".json": "application/json", ".svg": "image/svg+xml", ".webp": "image/webp",
  ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif",
  ".woff2": "font/woff2", ".woff": "font/woff", ".mp4": "video/mp4", ".webm": "video/webm",
  ".ico": "image/x-icon", ".txt": "text/plain", ".xml": "application/xml",
};
const COMPRESSIBLE = /\.(html|css|js|json|svg|txt|xml)$/;
const HASHED = /\.(min\.)?[0-9a-f]{16,}\./; // hugo fingerprint segment
const cache = new Map();

function bodyFor(file, accept) {
  const key = `${file}|${accept.includes("br") ? "br" : "gz"}`;
  if (cache.has(key)) return cache.get(key);
  const raw = fs.readFileSync(file);
  let body = raw, enc = null;
  if (COMPRESSIBLE.test(file)) {
    if (accept.includes("br")) { body = zlib.brotliCompressSync(raw, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 5 } }); enc = "br"; }
    else if (accept.includes("gzip")) { body = zlib.gzipSync(raw, { level: 9 }); enc = "gzip"; }
  }
  const out = { body, enc };
  cache.set(key, out);
  return out;
}

http.createServer((req, res) => {
  try {
    const url = new URL(req.url, "http://127.0.0.1");
    let p = decodeURIComponent(url.pathname);
    if (p.endsWith("/")) p += "index.html";
    let file = path.join(root, p);
    if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
      const html = path.join(root, p.replace(/\/?$/, ".html"));
      const dirHtml = path.join(root, p, "index.html");
      if (fs.existsSync(dirHtml)) file = dirHtml; else if (fs.existsSync(html)) file = html;
      else { res.writeHead(404).end("not found"); return; }
    }
    const ext = path.extname(file).toLowerCase();
    const { body, enc } = bodyFor(file, req.headers["accept-encoding"] || "");
    const headers = { "Content-Type": MIME[ext] || "application/octet-stream", "Vary": "Accept-Encoding" };
    if (enc) headers["Content-Encoding"] = enc;
    if (ext === ".html") headers["Cache-Control"] = "no-cache";
    else if (HASHED.test(path.basename(file))) headers["Cache-Control"] = "public, max-age=31536000, immutable";
    else if (/\.(woff2|webp|png|svg|ico)$/.test(ext)) headers["Cache-Control"] = "public, max-age=86400";
    else headers["Cache-Control"] = "public, max-age=3600";
    res.writeHead(200, headers).end(body);
  } catch (e) { res.writeHead(500).end(String(e)); }
}).listen(port, "127.0.0.1", () => console.log(`perf-server ${root} on http://127.0.0.1:${port}`));
