#!/usr/bin/env node
/**
 * fetch-images.mjs — One-time image self-hosting migration
 * ---------------------------------------------------------
 * Run this from the project root once. It will:
 *   1. Find every image.pollinations.ai URL across all .html files
 *   2. Download each image to images/photos/ with a stable filename
 *   3. Rewrite the HTML so every <img src=...> points to the local file
 *
 * Usage:
 *   node scripts/fetch-images.mjs
 *
 * Requires Node 18+ (built-in fetch). No npm install needed.
 *
 * Safe to run multiple times — won't re-download existing files.
 */

import { readFile, writeFile, mkdir, access } from 'node:fs/promises';
import { glob } from 'node:fs/promises';
import { dirname, relative, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';

const root = resolve(fileURLToPath(import.meta.url), '../..');
const photosDir = join(root, 'images', 'photos');

// Polyfill: `glob` from fs/promises is Node 22+. Use a manual walker for older versions.
async function findHtml(dir, results = []) {
  const { readdir, stat } = await import('node:fs/promises');
  const entries = await readdir(dir, { withFileTypes: true });
  for (const entry of entries) {
    const full = join(dir, entry.name);
    if (entry.isDirectory()) {
      if (['node_modules', '.git', 'images', 'css', 'js', 'functions', 'scripts'].includes(entry.name)) continue;
      await findHtml(full, results);
    } else if (entry.name.endsWith('.html')) {
      results.push(full);
    }
  }
  return results;
}

async function exists(path) {
  try { await access(path); return true; } catch { return false; }
}

function deriveFilename(url) {
  // Use the seed parameter as the unique key; fall back to a hash
  const seedMatch = url.match(/seed=(\d+)/);
  const widthMatch = url.match(/width=(\d+)/);
  const heightMatch = url.match(/height=(\d+)/);
  const promptMatch = url.match(/prompt\/([^?]+)/);
  const seed = seedMatch ? seedMatch[1] : createHash('md5').update(url).digest('hex').slice(0, 8);
  // Take first three significant words from the prompt for filename hint
  let hint = '';
  if (promptMatch) {
    hint = decodeURIComponent(promptMatch[1])
      .toLowerCase()
      .replace(/[^a-z0-9 ]/g, '')
      .split(/\s+/)
      .filter(w => w.length > 3 && !['photography', 'editorial', 'cinematic', 'premium', 'with', 'and', 'background'].includes(w))
      .slice(0, 3)
      .join('-');
  }
  return `${seed}-${hint || 'image'}.jpg`;
}

async function downloadImage(url, destPath) {
  if (await exists(destPath)) return { skipped: true };
  const res = await fetch(url, { redirect: 'follow' });
  if (!res.ok) throw new Error(`Fetch failed: ${res.status}`);
  const buf = Buffer.from(await res.arrayBuffer());
  await writeFile(destPath, buf);
  return { skipped: false, bytes: buf.length };
}

async function main() {
  console.log('CentreKey image self-hosting migration\n');
  await mkdir(photosDir, { recursive: true });

  const htmlFiles = await findHtml(root);
  console.log(`Found ${htmlFiles.length} HTML files to scan.\n`);

  // Pass 1: collect every unique pollinations URL
  const urlPattern = /https:\/\/image\.pollinations\.ai\/[^"'\s]+/g;
  const urlMap = new Map(); // url -> filename

  for (const file of htmlFiles) {
    const content = await readFile(file, 'utf8');
    const matches = content.match(urlPattern) || [];
    for (const url of matches) {
      if (!urlMap.has(url)) urlMap.set(url, deriveFilename(url));
    }
  }

  console.log(`Found ${urlMap.size} unique pollinations URLs.\n`);

  // Pass 2: download each
  let downloaded = 0, skipped = 0, failed = 0;
  for (const [url, filename] of urlMap) {
    const dest = join(photosDir, filename);
    try {
      const result = await downloadImage(url, dest);
      if (result.skipped) {
        skipped++;
        process.stdout.write(`  · skip ${filename}\n`);
      } else {
        downloaded++;
        process.stdout.write(`  ✓ saved ${filename} (${(result.bytes / 1024).toFixed(0)} KB)\n`);
      }
    } catch (err) {
      failed++;
      console.error(`  ✗ FAILED ${filename}: ${err.message}`);
    }
  }

  console.log(`\nDownloads: ${downloaded} new, ${skipped} cached, ${failed} failed.\n`);
  if (failed) {
    console.error('Some images failed. Run again to retry, or check your network.');
    process.exit(1);
  }

  // Pass 3: rewrite HTML to local paths
  console.log('Rewriting HTML files...\n');
  let modified = 0;
  for (const file of htmlFiles) {
    let content = await readFile(file, 'utf8');
    let changed = false;
    for (const [url, filename] of urlMap) {
      if (content.includes(url)) {
        // Compute relative path from this file's directory to images/photos/filename
        const fileDir = dirname(file);
        const localPath = relative(fileDir, join(photosDir, filename)).replaceAll('\\', '/');
        content = content.replaceAll(url, localPath);
        changed = true;
      }
    }
    if (changed) {
      await writeFile(file, content);
      modified++;
      console.log(`  ✓ ${relative(root, file)}`);
    }
  }

  console.log(`\nUpdated ${modified} HTML files.\nDone. Commit images/photos/ and the modified HTML files.`);
}

main().catch(err => {
  console.error('Fatal:', err);
  process.exit(1);
});
