#!/usr/bin/env node
/**
 * Layer 2 Optional Token-Saving Headless Geometry Probe for MyDev Design.
 *
 * Opens a local HTML prototype (file://) at Desktop (1440x900) and Mobile (375x812)
 * with ?audit=1 (toolbar hidden), measures exact rendered geometry via
 * getBoundingClientRect(), saves clean PNG screenshots locally, and prints ONLY a
 * compact JSON defect summary (~200 tokens) — zero DOM dumps to LLM!
 *
 * Gracefully outputs status="SKIPPED" if playwright/playwright-core is not installed.
 *
 * Usage:
 *   node scripts/check_html_geometry.mjs path/to/prototype.html [--screenshots-dir path/to/screenshots]
 */

import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

function parseArgs(argv) {
  const opts = { htmlPath: "", screenshotsDir: "", screen: "", state: "ideal", theme: "light" };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--screenshots-dir" && argv[i + 1]) {
      opts.screenshotsDir = argv[++i];
    } else if (arg === "--screen" && argv[i + 1]) {
      opts.screen = argv[++i];
    } else if (arg === "--state" && argv[i + 1]) {
      opts.state = argv[++i];
    } else if (arg === "--theme" && argv[i + 1]) {
      opts.theme = argv[++i];
    } else if (!arg.startsWith("-") && !opts.htmlPath) {
      opts.htmlPath = arg;
    }
  }
  return opts;
}

async function loadPlaywright() {
  for (const pkg of ["playwright", "playwright-core"]) {
    try {
      return await import(pkg);
    } catch {
      // try next package
    }
  }
  return null;
}

function findSystemBrowser() {
  const candidates =
    process.platform === "win32"
      ? [
          "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
          "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
          "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        ]
      : process.platform === "darwin"
        ? [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
          ]
        : ["/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome"];

  return candidates.find((p) => fs.existsSync(p)) || null;
}

async function auditViewport(page, label, width, height, screenshotPath) {
  await page.setViewportSize({ width, height });
  await page.waitForTimeout(150);

  const metrics = await page.evaluate((isMobile) => {
    const docOverflowPx = Math.max(0, Math.round(document.documentElement.scrollWidth - window.innerWidth));
    const overflowing = [];
    const clippedText = [];
    const tinyTouchTargets = [];

    const describeEl = (el) => {
      const id = el.id ? `#${el.id}` : "";
      const cls =
        typeof el.className === "string" && el.className.trim()
          ? "." + el.className.trim().split(/\s+/).slice(0, 2).join(".")
          : "";
      return `${el.tagName.toLowerCase()}${id}${cls}`;
    };

    const isVisible = (el) => {
      const style = window.getComputedStyle(el);
      if (style.display === "none" || style.visibility === "hidden" || parseFloat(style.opacity) === 0) {
        return false;
      }
      const rect = el.getBoundingClientRect();
      return rect.width > 0 && rect.height > 0;
    };

    document.querySelectorAll("body *").forEach((el) => {
      if (el.closest("[data-workbench-bar]")) return;
      if (!isVisible(el)) return;
      const rect = el.getBoundingClientRect();
      const style = window.getComputedStyle(el);

      if (rect.right > window.innerWidth + 2 && overflowing.length < 5) {
        overflowing.push({
          element: describeEl(el),
          overflowPx: Math.round(rect.right - window.innerWidth),
        });
      }

      if (
        ["H1", "H2", "H3", "BUTTON", "LABEL", "SPAN", "P"].includes(el.tagName) &&
        el.scrollWidth > el.clientWidth + 3 &&
        style.textOverflow !== "ellipsis" &&
        style.overflowX !== "auto" &&
        style.overflowX !== "scroll" &&
        clippedText.length < 5
      ) {
        clippedText.push({
          element: describeEl(el),
          text: (el.textContent || "").trim().slice(0, 40),
          clipPx: Math.round(el.scrollWidth - el.clientWidth),
        });
      }

      if (
        isMobile &&
        (["BUTTON", "INPUT", "SELECT"].includes(el.tagName) || el.getAttribute("role") === "button") &&
        (rect.width < 44 || rect.height < 44) &&
        tinyTouchTargets.length < 5
      ) {
        tinyTouchTargets.push({
          element: describeEl(el),
          size: `${Math.round(rect.width)}x${Math.round(rect.height)}`,
        });
      }
    });

    return { docOverflowPx, overflowing, clippedText, tinyTouchTargets };
  }, width <= 480);

  if (screenshotPath) {
    fs.mkdirSync(path.dirname(screenshotPath), { recursive: true });
    await page.screenshot({ path: screenshotPath, fullPage: true });
  }

  return { viewport: `${label} (${width}x${height})`, ...metrics, screenshot: screenshotPath || null };
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (!opts.htmlPath) {
    console.error("Usage: node check_html_geometry.mjs <prototype.html> [--screenshots-dir <dir>]");
    process.exit(1);
  }

  const resolvedHtml = path.resolve(opts.htmlPath);
  if (!fs.existsSync(resolvedHtml)) {
    console.log(JSON.stringify({ status: "FAIL", error: `File not found: ${resolvedHtml}` }, null, 2));
    process.exit(1);
  }

  const pw = await loadPlaywright();
  if (!pw) {
    console.log(
      JSON.stringify(
        {
          status: "SKIPPED",
          reason: "playwright / playwright-core not installed; Layer 1 audit_html_prototype.py remains active.",
          install_hint: "npm i -D playwright (or playwright-core with system Edge/Chrome)",
        },
        null,
        2,
      ),
    );
    process.exit(0);
  }

  const execPath = findSystemBrowser();
  const launchOpts = { headless: true };
  if (execPath) launchOpts.executablePath = execPath;

  let browser;
  try {
    try {
      browser = await pw.chromium.launch(launchOpts);
    } catch {
      browser = await pw.chromium.launch({ headless: true });
    }

    const page = await browser.newPage();
    const consoleErrors = [];
    page.on("console", (msg) => {
      if (msg.type() === "error") consoleErrors.push(msg.text().slice(0, 140));
    });
    page.on("pageerror", (err) => consoleErrors.push(String(err).slice(0, 140)));

    const url = new URL(pathToFileURL(resolvedHtml).href);
    url.searchParams.set("audit", "1");
    if (opts.screen) url.searchParams.set("screen", opts.screen);
    if (opts.state) url.searchParams.set("state", opts.state);
    if (opts.theme) url.searchParams.set("theme", opts.theme);

    await page.goto(url.href, { waitUntil: "networkidle", timeout: 15000 }).catch(() => {});

    const desktopShot = opts.screenshotsDir ? path.resolve(opts.screenshotsDir, "desktop.png") : "";
    const mobileShot = opts.screenshotsDir ? path.resolve(opts.screenshotsDir, "mobile-375.png") : "";

    const desktop = await auditViewport(page, "desktop", 1440, 900, desktopShot);
    const mobile = await auditViewport(page, "mobile", 375, 812, mobileShot);

    const hasDefects =
      consoleErrors.length > 0 ||
      desktop.docOverflowPx > 0 ||
      mobile.docOverflowPx > 0 ||
      desktop.clippedText.length > 0 ||
      mobile.clippedText.length > 0 ||
      mobile.tinyTouchTargets.length > 0;

    const report = {
      status: hasDefects ? "FAIL" : "PASS",
      html_path: resolvedHtml,
      console_errors: consoleErrors.slice(0, 5),
      viewports: [desktop, mobile],
    };

    console.log(JSON.stringify(report, null, 2));
    process.exit(hasDefects ? 1 : 0);
  } finally {
    if (browser) await browser.close();
  }
}

main().catch((err) => {
  console.log(JSON.stringify({ status: "FAIL", error: String(err) }, null, 2));
  process.exit(1);
});
