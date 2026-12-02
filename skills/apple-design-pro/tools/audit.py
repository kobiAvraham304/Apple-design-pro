#!/usr/bin/env python3
"""Local, opt-in UI audit. No clicks, login, crawling or uploads."""
import argparse
import hashlib
import ipaddress
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

SCHEMA = 1
CHECKS = ["document-overflow", "missing-name", "missing-alt", "small-target"]


def local_url(url):
    try:
        p = urlsplit(url)
        host = p.hostname
        return (p.scheme in ("http", "https") and not p.username and not p.password
                and (host == "localhost" or ipaddress.ip_address(host).is_loopback))
    except (ValueError, TypeError):
        return False


def compare(before, after):
    def validate(report):
        if report.get("schema") != SCHEMA or report.get("checks") != CHECKS:
            raise ValueError("Incompatible report schema or checks")
        if not report.get("pages") or any(p.get("status") != "scanned" for p in report["pages"]):
            raise ValueError("Both reports must have complete scans")
        return {(p["route"], p["route_key"], p["width"], p["height"], p["direction"], p["theme"]) for p in report["pages"]}
    if validate(before) != validate(after):
        raise ValueError("Scan scopes differ; rerun identical routes and settings")
    def keys(report):
        return {(p["route"], p["route_key"], p["width"], p["height"], p["direction"], p["theme"], f["check"], f["node"])
                for p in report["pages"] for f in p["findings"]}
    a, b = keys(before), keys(after)
    return {"new": sorted(b-a), "cleared": sorted(a-b), "unchanged": sorted(a&b)}


COLLECT = r"""() => {
  const findings = [];
  const root = document.documentElement;
  const add = (check, node, detail) => findings.push({check, node, detail});
  const path = el => {
    const parts = [];
    while (el && el !== document.documentElement) {
      const siblings = el.parentElement ? [...el.parentElement.children].filter(x => x.tagName === el.tagName) : [el];
      parts.unshift(el.tagName.toLowerCase() + ':' + (siblings.indexOf(el)+1));
      el = el.parentElement;
    }
    return parts.join('/');
  };
  const visible = el => {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility === 'visible' && !el.closest('[hidden],[inert],[aria-hidden="true"]');
  };
  const label = el => {
    const refs = (el.getAttribute('aria-labelledby') || '').trim().split(/\s+/).filter(Boolean);
    return refs.some(id => document.getElementById(id)?.textContent.trim()) ||
      !!el.getAttribute('aria-label')?.trim() || !!el.getAttribute('title')?.trim() ||
      [...(el.labels || [])].some(x => x.textContent.trim()) ||
      (el.matches('button,a,[role="button"],[role="link"],summary') &&
        (!!el.textContent.trim() || [...el.querySelectorAll('img[alt]')].some(x => x.alt.trim()))) ||
      (el.matches('input[type="submit"],input[type="reset"],input[type="button"]') &&
        (!!el.value || !el.matches('input[type="button"]'))) ||
      (el.matches('input[type="image"]') && !!el.alt.trim());
  };
  if (root.scrollWidth > root.clientWidth + 2) add('document-overflow','html',root.scrollWidth-root.clientWidth);
  for (const el of document.querySelectorAll('button,a[href],input:not([type="hidden"]),select,textarea,[role="button"],[role="link"],summary,img')) {
    if (!visible(el)) continue;
    const r = el.getBoundingClientRect();
    if (el.matches('img')) {
      if (!el.hasAttribute('alt') && !el.matches('[role="presentation"],[role="none"]')) add('missing-alt',path(el),'Review image alternative');
      continue;
    }
    if (!label(el)) add('missing-name',path(el),'Review accessible name');
    if (matchMedia('(pointer: coarse)').matches && !el.matches('a,summary') && !el.disabled &&
        (r.width < 44 || r.height < 44)) add('small-target',path(el),[Math.round(r.width),Math.round(r.height)]);
  }
  return {direction: getComputedStyle(root).direction, findings};
}"""


def scan(urls, widths, theme, executable=None):
    from playwright.sync_api import sync_playwright
    report = {"schema": SCHEMA, "checks": CHECKS, "pages": [], "limits": [
        "Heuristic DOM checks, not WCAG certification; no interaction, contrast or auth tests.",
        "Top document only; shadow DOM, frames, offscreen application states and accessible-name edge cases need manual review.",
        "Non-local and non-GET/HEAD requests are intercepted on a best-effort basis, not a network sandbox. Use trusted local test pages without secrets; external integrations may fail. No screenshot or page text saved."]}
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=executable) if executable else p.chromium.launch()
        try:
            for i, url in enumerate(urls):
                for width in widths:
                    height = 844 if width < 768 else 900
                    row = {"route": i+1, "route_key": hashlib.sha256(url.encode()).hexdigest()[:16], "width": width, "height": height, "theme": theme, "status": "error"}
                    report["pages"].append(row)
                    ctx = browser.new_context(viewport={"width": width, "height": height}, has_touch=width<768,
                                              is_mobile=width<768, color_scheme=theme, service_workers="block")
                    blocked = []
                    try:
                        def intercept(route):
                            if local_url(route.request.url) and route.request.method in ("GET", "HEAD"):
                                route.continue_()
                            else:
                                blocked.append(1)
                                route.abort()
                        ctx.route("**/*", intercept)
                        page = ctx.new_page()
                        page_errors, console_errors = [], []
                        page.on("pageerror", lambda _: page_errors.append(1))
                        page.on("console", lambda msg: console_errors.append(1) if msg.type == "error" else None)
                        response = page.goto(url, wait_until="domcontentloaded", timeout=15000)
                        if response is None or response.status >= 400 or not local_url(page.url):
                            row["error"] = "Navigation failed or non-local redirect"
                            continue
                        page.evaluate("() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1500))])")
                        page.wait_for_timeout(300)
                        row.update(page.evaluate(COLLECT))
                        row.update(status="scanned", blocked_requests=len(blocked), page_errors=len(page_errors), console_errors=len(console_errors))
                    except Exception as exc:
                        row["error"] = type(exc).__name__
                    finally:
                        ctx.close()
        finally:
            browser.close()
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", action="append", required=True, help="Explicit loopback URL; repeat for each safe route")
    parser.add_argument("--width", type=int, action="append")
    parser.add_argument("--theme", choices=["light", "dark"], default="light")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--chromium", help="Optional local Chromium executable")
    args = parser.parse_args()
    widths = list(dict.fromkeys(args.width or [390, 1280]))
    if not all(local_url(u) for u in args.url) or not all(240 <= w <= 2560 for w in widths):
        parser.error("Use explicit loopback HTTP(S) URLs and widths 240–2560")
    if len(args.url)*len(widths) > 60:
        parser.error("Limit each run to 60 route/viewport combinations")
    if args.out.exists():
        parser.error("Output already exists; choose a fresh file")
    try:
        report = scan(args.url, widths, args.theme, args.chromium)
        if args.baseline:
            report["comparison"] = compare(json.loads(args.baseline.read_text()), report)
        with args.out.open("x", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        count = sum(len(p.get("findings", [])) for p in report["pages"])
        print(f"{len(report['pages'])} scans; {count} heuristic findings; report: {args.out}")
        return 2 if any(p["status"] != "scanned" for p in report["pages"]) else 1 if count else 0
    except Exception as exc:
        print(f"Audit unavailable: {type(exc).__name__}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
