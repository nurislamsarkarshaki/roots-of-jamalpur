#!/usr/bin/env python3
"""Run from the site root, AFTER generate.py. Safe to run repeatedly."""
import json
BASE = "https://bokshiganj.jamalpur.gov.bd/pages/static-pages/"
SCHOOL, HAT = BASE + "6973bc83c4774958d7bbf3a4", BASE + "69708f18a31054345f15d14b"
U = {  # slug: (schools[(bn,en)], markets[(bn,en)])
 "sadhurpara": ([("সাধুরপাড়া নজরুল ইসলাম উচ্চ বিদ্যালয়","Sadhurpara Nazrul Islam High School"),("সাধুরপাড়া এ.কে.ইউ. দাখিল মাদ্রাসা","Sadhurpara A.K.U. Dakhil Madrasa")], []),
 "battajore": ([("বাট্রাজোড় নগর মামুদ উচ্চ বিদ্যালয়","Battajore Nagar Mamud High School"),("বাট্রাজোড় কে.আর.আই. ফাজিল মাদ্রাসা","Battajore K.R.I. Fazil Madrasa")], [("বাট্টাজোর নতুন বাজার","Battajore Notun Bazar"),("বাট্টাজোড় জিন্নাহ বাজার","Battajore Jinnah Bazar")]),
 "nilakkhia": ([("নিলাক্ষিয়া পাবলিক কলেজ","Nilakkhia Public College"),("নীলাখিয়া আর.জে. পাইলট উচ্চ বিদ্যালয়","Nilakkhia R.J. Pilot High School"),("নিলাখিয়া আঃ আঃ সালাম নিম্ন মাধ্যমিক বিদ্যালয়","Nilakkhia A. A. Salam Junior Secondary School")], [("নিলক্ষিয়া হাটবাজার","Nilakkhia Haat Bazar")]),
 "dhanua": ([("ধানুয়া কামালপুর কো-অপারেটিভ উচ্চ বিদ্যালয়","Dhanua Kamalpur Co-operative High School"),("ধানুয়া কামালপুর দাখিল মাদ্রাসা","Dhanua Kamalpur Dakhil Madrasa")], [("ধানুয়াকামালপুর বাজার","Dhanua Kamalpur Bazar")]),
 "bagarchar": ([("বগারচর আদর্শ বালিকা উচ্চ বিদ্যালয়","Bagarchar Adarsha Girls' High School"),("বগারচর টালিয়াপাড়া সাবানউল্লাহ দাখিল মাদ্রাসা","Bagarchar Taliapara Sabanullah Dakhil Madrasa")], []),
}
def block(slug, lang):
    i = 0 if lang == "bn" else 1
    s, m = U[slug]
    t = (("শিক্ষা প্রতিষ্ঠান", "হাট-বাজার", "নিচের নামগুলোতে ইউনিয়নের নাম আছে; উপজেলার তালিকায় ঠিকানা দেওয়া নেই।", "শিক্ষা প্রতিষ্ঠানের তালিকা (পোর্টালে হালনাগাদ: ২৮ আগস্ট ২০১৩)", "হাট-বাজার ইজারা তালিকা (বাংলা ১৪২৮ সন)", "সূত্র") if lang == "bn" else
         ("Educational institutions", "Markets", "The names below include the union’s name; the upazila lists give no addresses.", "institution list (portal update: 28 August 2013)", "market lease list (Bangla year 1428)", "Source"))
    ul = lambda items: "<ul>" + "".join(f"<li>{x[i]}</li>" for x in items) + "</ul>"
    a = lambda url, label: f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
    h = f'<div id="union-local"><h3>{t[0]}</h3><p>{t[2]}</p>{ul(s)}<p>{t[5]}: {a(SCHOOL, t[3])}</p>'
    if m: h += f'<h3>{t[1]}</h3>{ul(m)}<p>{t[5]}: {a(HAT, t[4])}</p>'
    return h + "</div>"
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s): open(f, "w", encoding="utf-8", newline="").write(s)
for lang in ("bn", "en"):
    for slug in U:
        f = f"{lang}/union/bakshiganj/{slug}/index.html"; s = read(f)
        if 'id="union-local"' not in s:
            assert s.count("</article>") == 1, f
            write(f, s.replace("</article>", block(slug, lang) + "</article>"))
    f = f"app-{lang}.js"; s = read(f)
    if "function rojUnion" not in s:
        hook = "rojVideo();};"
        assert s.count(hook) == 1, "run apply_dec21_video_fb.py first"
        data = {k: {l: block(k, l) for l in ("bn", "en")} for k in U}
        fn = ('function rojUnion(){\n'
              '  var m=(location.hash||"").match(/^#\\/(?:(?:en|bn)\\/)?union\\/bakshiganj\\/([a-z-]+)/);\n'
              f'  var v={json.dumps(data, ensure_ascii=False)};\n'
              '  var a=document.querySelector("#pageView article.article");\n'
              '  if(!m||!v[m[1]]||!a||document.getElementById("union-local"))return;\n'
              '  a.insertAdjacentHTML("beforeend",v[m[1]][ROJ_LANG==="en"?"en":"bn"]);\n}\n')
        s = s.replace("var rojRouteOrig=route;", fn + "var rojRouteOrig=route;", 1)
        write(f, s.replace(hook, "rojVideo();rojUnion();};"))

