import { copyFile, mkdir } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const destination = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

await mkdir(destination, { recursive: true });
const target = join(destination, "entry.png");
await copyFile(join(here, "entry.png"), target);
console.log(`Placed entry.png in ${target}`);
