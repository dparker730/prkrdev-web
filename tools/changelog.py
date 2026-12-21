"""Regenerate changelog.html and feed.xml from this repo's git log. Run: python tools/changelog.py"""
import subprocess, html, datetime, email.utils
SITE = "https://www.prkrdev.com"
log = subprocess.check_output(["git", "log", "--pretty=%H\t%aI\t%s"], text=True, encoding="utf-8").splitlines()
rows = [l.split("\t", 2) for l in log]
rows = [(h, datetime.datetime.fromisoformat(d), s) for h, d, s in rows]
items, last = [], None
for h, d, s in rows:
    day = d.strftime("%b %d, %Y")
    if day != last:
        items.append(f"<h2>{day}</h2>")
        last = day
    items.append(f'<p><a href="https://github.com/dparker730/prkrdev-web/commit/{h}">{h[:7]}</a> {html.escape(s)}</p>')
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Changelog — PRKRdev</title><meta name="description" content="What changed on prkrdev.com, from the git history.">
<link rel="canonical" href="{SITE}/changelog.html"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="PRKRdev changelog" href="/feed.xml">
<style>:root{{color-scheme:dark}}body{{margin:0;background:#0a1118;color:#eaf6ff;font:16px/1.6 system-ui,sans-serif}}
main{{max-width:640px;margin:0 auto;padding:10vh 24px 48px}}h1{{font:300 2rem ui-monospace,Consolas,monospace;margin:0 0 1.5rem}}h1 span,a{{color:#5ee1ff}}
h2{{font-size:.8rem;text-transform:uppercase;letter-spacing:.12em;color:#86a3b8;margin:2rem 0 .5rem}}p{{margin:0 0 .4rem}}
p a{{font:.85rem ui-monospace,Consolas,monospace;margin-right:8px}}</style></head>
<body><main><h1><span>&gt;</span> changelog<span>_</span></h1>
<p><a href="/">home</a> <a href="/feed.xml">rss</a></p>
{chr(10).join(items)}
</main></body></html>
"""
open("changelog.html", "w", encoding="utf-8", newline="\n").write(page)
entries = "".join(
    f"<item><title>{html.escape(s)}</title><link>https://github.com/dparker730/prkrdev-web/commit/{h}</link>"
    f"<guid isPermaLink=\"false\">{h}</guid><pubDate>{email.utils.format_datetime(d)}</pubDate></item>"
    for h, d, s in rows[:30])
feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>PRKRdev changelog</title><link>{SITE}/changelog.html</link>
<description>Changes to prkrdev.com</description>{entries}</channel></rss>
"""
open("feed.xml", "w", encoding="utf-8", newline="\n").write(feed)
print(len(rows), "commits")
