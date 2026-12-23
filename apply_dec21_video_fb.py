#!/usr/bin/env python3
"""Run from the site root, AFTER generate.py. Safe to run repeatedly."""
import glob, json
OLD, NEW = "61597255032492", "1494383550429453"
VIDEOS = {"jamalpur-sadar": "HOQj5SkyBt0", "melandaha": "a_p68NY8E30"}
TITLE = {"bn": "ভিডিও ডকুমেন্টারি", "en": "Video documentary"}
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s): open(f, "w", encoding="utf-8", newline="").write(s)
def block(lang, vid):
    return (f'<div id="upazila-video"><h3>{TITLE[lang]}</h3><iframe src="https://www.youtube-nocookie.com/embed/{vid}" '
            f'title="{TITLE[lang]}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen '
            'style="width:100%;aspect-ratio:16/9;border:0"></iframe></div>')
for f in glob.glob("**/*.html", recursive=True) + glob.glob("app-*.js"):
    s = read(f)
    t = s.replace("facebook.com/profile.php?id=" + OLD, "facebook.com/" + NEW).replace("m.me/" + OLD, "m.me/" + NEW)
    if t != s: write(f, t)
for lang in ("bn", "en"):
    for slug, vid in VIDEOS.items():
        f = f"{lang}/upazila/{slug}/index.html"
        s = read(f); tag = '<article class="article">'
        if 'id="upazila-video"' not in s:
            assert s.count(tag) == 1, f
            write(f, s.replace(tag, tag + block(lang, vid)))
    f = f"app-{lang}.js"; s = read(f)
    if "function rojVideo" not in s:
        hook = "rojTitleLang();rojShareButtons();};"
        assert s.count(hook) == 1, f
        blocks = {slug: {l: block(l, v) for l in ("bn", "en")} for slug, v in VIDEOS.items()}
        fn = ('function rojVideo(){\n'
              '  var m=(location.hash||"").match(/^#\\/(?:(?:en|bn)\\/)?upazila\\/([a-z-]+)/);\n'
              f'  var v={json.dumps(blocks, ensure_ascii=False)};\n'
              '  var a=document.querySelector("#pageView article.article");\n'
              '  if(!m||!v[m[1]]||!a||document.getElementById("upazila-video"))return;\n'
              '  a.insertAdjacentHTML("afterbegin",v[m[1]][ROJ_LANG==="en"?"en":"bn"]);\n}\n')
        s = s.replace("var rojRouteOrig=route;", fn + "var rojRouteOrig=route;", 1)
        write(f, s.replace(hook, "rojTitleLang();rojShareButtons();rojVideo();};"))

