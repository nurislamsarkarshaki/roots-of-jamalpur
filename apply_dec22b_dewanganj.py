#!/usr/bin/env python3
"""Run from the site root, AFTER generate.py and apply_dec22_unions.py. Safe to run repeatedly."""
import json
SRC = ["https://dewangonj.jamalpur.gov.bd/bn/site/view/Hatbazar", "https://dewangonj.jamalpur.gov.bd/pages/hatbazar"]
U = {
 "hatebhanga": [("কাঠারবিল","Katharbil")],
 "par-ramrampur": [("ডিগ্রীরচর","Digrirchar"),("তারাটিয়া","Taratia"),("মোয়ামারি","Moamari")],
 "dewanganj": [("খড়মা","Kharma")],
 "dangdhara": [("কাউনিয়ার চর হাট","Kauniyar Char Haat"),("বাঘার চর হাট","Baghar Char Haat")],
 "bahadurabad": [("ঝালরচর","Jhalarchar"),("বাহাদুরাবাদ","Bahadurabad"),("শাহজাদপুর","Shahjadpur")],
}
def block(slug, lang):
    i = 0 if lang == "bn" else 1
    t = (("হাট-বাজার", "দেওয়ানগঞ্জ উপজেলা পোর্টালের হাট-বাজার তালিকায় এই ইউনিয়নের ঠিকানায় থাকা নাম (ডিসেম্বর ২০২৬-এ দেখা):", "সূত্র", "হাট-বাজার তালিকা (১)", "হাট-বাজার তালিকা (২)") if lang == "bn" else
         ("Markets", "Names listed with this union’s address on the Dewanganj upazila portal’s market lists (checked December 2026):", "Source", "market list (1)", "market list (2)"))
    li = "".join(f"<li>{x[i]}</li>" for x in U[slug])
    a = lambda u, l: f'<a href="{u}" target="_blank" rel="noopener">{l}</a>'
    return (f'<div id="union-local"><h3>{t[0]}</h3><p>{t[1]}</p><ul>{li}</ul>'
            f'<p>{t[2]}: {a(SRC[0], t[3])}; {a(SRC[1], t[4])}</p></div>')
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s): open(f, "w", encoding="utf-8", newline="").write(s)
for lang in ("bn", "en"):
    for slug in U:
        f = f"{lang}/union/dewanganj/{slug}/index.html"; s = read(f)
        if 'id="union-local"' not in s:
            assert s.count("</article>") == 1, f
            write(f, s.replace("</article>", block(slug, lang) + "</article>"))
    f = f"app-{lang}.js"; s = read(f)
    if "function rojUnionD" not in s:
        hook = "rojUnion();};"
        assert s.count(hook) == 1, "run apply_dec22_unions.py first"
        data = {k: {l: block(k, l) for l in ("bn", "en")} for k in U}
        fn = ('function rojUnionD(){\n'
              '  var m=(location.hash||"").match(/^#\\/(?:(?:en|bn)\\/)?union\\/dewanganj\\/([a-z-]+)/);\n'
              f'  var v={json.dumps(data, ensure_ascii=False)};\n'
              '  var a=document.querySelector("#pageView article.article");\n'
              '  if(!m||!v[m[1]]||!a||document.getElementById("union-local"))return;\n'
              '  a.insertAdjacentHTML("beforeend",v[m[1]][ROJ_LANG==="en"?"en":"bn"]);\n}\n')
        s = s.replace("var rojRouteOrig=route;", fn + "var rojRouteOrig=route;", 1)
        write(f, s.replace(hook, "rojUnion();rojUnionD();};"))

