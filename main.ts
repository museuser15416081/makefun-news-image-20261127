import * as fs from 'fs';
import * as path from 'path';

function main() {
  const entryPath = path.join(__dirname, 'entry.png');
  const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
  const outputPath = path.join(outputDir, 'entry.png');

  if (!fs.existsSync(entryPath)) {
    console.error(`entry.png is missing: ${entryPath}`);
    process.exit(1);
  }

  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
    console.log(`Created output directory: ${outputDir}`);
  }

  fs.copyFileSync(entryPath, outputPath);
  console.log(`Copied ${entryPath} -> ${outputPath}`);
}

main();
