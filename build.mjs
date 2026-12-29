import { copyFileSync, mkdirSync, cpSync } from "node:fs";
mkdirSync("dist", { recursive: true });
for (const name of ["index.html", "app.js", "style.css", "local.js"])
  copyFileSync(name, "dist/" + name);
const root = "node_modules/pdfjs-dist/";
for (const name of ["pdf.min.mjs", "pdf.worker.min.mjs"])
  copyFileSync(root + "build/" + name, "dist/" + name);
for (const folder of ["standard_fonts", "cmaps", "wasm"])
  cpSync(root + folder, "dist/" + folder, { recursive: true });
copyFileSync(root + "LICENSE", "dist/pdfjs-license.txt");
