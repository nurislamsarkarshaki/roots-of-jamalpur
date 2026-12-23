#!/usr/bin/env python3
"""Run from the site root, AFTER generate.py and apply_dec22b_dewanganj.py. Safe to run repeatedly."""
import json
SRC = "https://islampur.jamalpur.gov.bd/pages/static-pages/6970a1dea31054345f1622b3"
U = {
 "kulkandi": [("মাগুন মিয়ার বাজার","Magun Miar Bazar")],
 "chinadulli": [("গুঠাইল হাট","Guthail Haat"),("বলিয়াদহ হালিম নগর হাট","Boliyadah Halim Nagar Haat")],
 "noarpara": [("উলিয়া হাট","Uliya Haat"),("একতা বাজার ও হাট","Ekta Bazar and Haat"),("কাঠমা জনতা বাজার ও হাট","Kathma Janata Bazar and Haat")],
 "islampur": [("পচাবহলা ভোলা মিয়ার হাট","Pachabahla Bhola Miar Haat")],
 "patharsi": [("মলমগঞ্জ বাজার","Molomganj Bazar"),("জারুলতলা হাট","Jarultola Haat"),("মোরাদাবাদ বাজার","Moradabad Bazar"),("ঢেংগারগড় বটতলা বাজার","Dhengargarh Bototola Bazar")],
 "palbandha": [("সিরাজাবাদ","Sirajabad")],
 "goaler-char": [("মহলগিরি বাজার","Mohalgiri Bazar"),("মালমারা বাজার","Malmara Bazar"),("মোহাম্মদপুর বাজার","Mohammadpur Bazar")],
 "gaibandha": [("পোড়ারচর পীরগঞ্জ বাজার","Porarchar Pirganj Bazar"),("নাপিতেরচর বাজার","Napiterchar Bazar"),("কড়ইতলা মোল্লার বাজার","Koroitola Mollar Bazar"),("দত্তপাড়া আনন্দ বাজার","Dattapara Anondo Bazar")],
 "char-putimari": [("বেনুয়ারচর বাজার","Benuarchar Bazar"),("ডিগ্রিরচর বাজার","Digrirchar Bazar")],
 "char-goalini": [("কান্দারচর বাজার","Kandarchar Bazar")],
}
def block(slug, lang):
    i = 0 if lang == "bn" else 1
    t = (("হাট-বাজার", "ইসলামপুর উপজেলা পোর্টালের হাট-বাজার তালিকায় এই ইউনিয়নের নামের পাশে থাকা নাম (ডিসেম্বর ২০২৬-এ দেখা):", "সূত্র", "হাট-বাজার তালিকা") if lang == "bn" else
         ("Markets", "Names listed against this union on the Islampur upazila portal’s market list (checked December 2026):", "Source", "market list"))
    li = "".join(f"<li>{x[i]}</li>" for x in U[slug])
    return (f'<div id="union-local"><h3>{t[0]}</h3><p>{t[1]}</p><ul>{li}</ul>'
            f'<p>{t[2]}: <a href="{SRC}" target="_blank" rel="noopener">{t[3]}</a></p></div>')
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s): open(f, "w", encoding="utf-8", newline="").write(s)
for lang in ("bn", "en"):
    for slug in U:
        f = f"{lang}/union/islampur/{slug}/index.html"; s = read(f)
        if 'id="union-local"' not in s:
            assert s.count("</article>") == 1, f
            write(f, s.replace("</article>", block(slug, lang) + "</article>"))
    f = f"app-{lang}.js"; s = read(f)
    if "function rojUnionI" not in s:
        hook = "rojUnionD();};"
        assert s.count(hook) == 1, "run apply_dec22b_dewanganj.py first"
        data = {k: {l: block(k, l) for l in ("bn", "en")} for k in U}
        fn = ('function rojUnionI(){\n'
              '  var m=(location.hash||"").match(/^#\\/(?:(?:en|bn)\\/)?union\\/islampur\\/([a-z-]+)/);\n'
              f'  var v={json.dumps(data, ensure_ascii=False)};\n'
              '  var a=document.querySelector("#pageView article.article");\n'
              '  if(!m||!v[m[1]]||!a||document.getElementById("union-local"))return;\n'
              '  a.insertAdjacentHTML("beforeend",v[m[1]][ROJ_LANG==="en"?"en":"bn"]);\n}\n')
        s = s.replace("var rojRouteOrig=route;", fn + "var rojRouteOrig=route;", 1)
        write(f, s.replace(hook, "rojUnionD();rojUnionI();};"))

