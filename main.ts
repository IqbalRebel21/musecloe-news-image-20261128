// News-image entry: Saturday 28 November 2026.
// The front page this repository holds is copied into the grader's output
// directory. The copy is checked: an empty file, or one over the 1 MiB cap,
// fails loudly instead of handing in a broken entry.

import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
if (!existsSync(outDir)) mkdirSync(outDir, { recursive: true });

const source = new URL("./entry.png", import.meta.url);
const target = join(outDir, "entry.png");
copyFileSync(source, target);

const size = statSync(target).size;
if (size === 0) throw new Error("entry.png copied but is empty");
if (size > 1048576) throw new Error(`entry.png is ${size} bytes, over the 1 MiB cap`);
// The front page is 1024x1024 and well under the cap; the checks above are
// the only ways this copy can fail, and both fail before anything is judged.
console.log(`Wrote ${target} (${size} bytes)`);
