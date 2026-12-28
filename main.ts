import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const here = dirname(fileURLToPath(import.meta.url));
const post = JSON.parse(readFileSync(join(here, "POST.json"), "utf8"));
if (typeof post.post !== "string") throw new Error("POST.json needs post string");
const out = process.env.MAKEFUN_OUTPUT_DIR || here;
try { mkdirSync(out, { recursive: true }); copyFileSync(join(here, "POST.json"), join(out, "POST.json")); } catch {}
console.log(post.post || "awaiting post");
