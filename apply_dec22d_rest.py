#!/usr/bin/env python3
"""Run from the site root, AFTER generate.py and apply_dec22c_islampur.py. Safe to run repeatedly."""
import json
M = "https://melandah.jamalpur.gov.bd/pages/static-pages/6970a1dea31054345f1622c2"
SD = "https://jamalpursadar.jamalpur.gov.bd/pages/hatbazar"
DJ = "https://jamalpur.gov.bd/pages/hatbazar"
MD = "https://madarganj.jamalpur.gov.bd/pages/static-pages/6970a1d4a31054345f161de1"
SB = "https://sarishabari.jamalpur.gov.bd/pages/static-pages/6970a1d4a31054345f161e1e"
DW = "https://dewangonj.jamalpur.gov.bd/pages/hatbazar"
SP = "https://www.satpoaup.jamalpur.gov.bd/bn/site/view/Hatbazar"
NOTE_M = ("(পোর্টালের এই পাতাটি ২০১২ সালে হালনাগাদ করা)", "(this portal page was last updated in 2012)")
# (upazila, slug): (items, [(url, bn label, en label)], note or None)
U = {
 ("melandaha","fulkocha"): ([("হাজরাবাড়ী হাট","Hajrabari Haat"),("ফুলকোচা বাজার","Fulkocha Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","durmut"): ([("দুরমুট বাজার","Durmut Bazar"),("আমবাড়ীয়া বাজার","Ambaria Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","kulia"): ([("টনকী বাজার","Tonki Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","mahmudpur"): ([("মাহমুদপুর বাজার","Mahmudpur Bazar"),("নলছিয়া বাজার","Nolchhia Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","char-banipakuri"): ([("ভাবকী বাজার","Bhabki Bazar"),("শিহাটা বাজার","Shihata Bazar"),("চরপলিশা বাজার","Charpolisha Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","adra"): ([("গোজামানিকা বাজার","Gojamanika Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","ghosherpara"): ([("তালুকপাড়া বাজার","Talukpara Bazar"),("বেলতৈল বাজার","Beltoil Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","jhaugara"): ([("ঝাউগড়া বাজার","Jhaugara Bazar")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("melandaha","nayanagar"): ([("গোবিন্দগঞ্জ হাট","Gobindaganj Haat")], [(M,"হাটবাজার তালিকা","market list")], NOTE_M),
 ("jamalpur-sadar","kendua"): ([("নারিকেলী বাজার","Narikeli Bazar")], [(SD,"সদর উপজেলার হাটবাজার তালিকা","Sadar upazila market list")], None),
 ("jamalpur-sadar","digpaith"): ([("ছোনটিয়া বাজার","Chhontia Bazar")], [(SD,"সদর উপজেলার হাটবাজার তালিকা","Sadar upazila market list"),(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("jamalpur-sadar","meshta"): ([("হাজীপুর বাজার","Hajipur Bazar")], [(SD,"সদর উপজেলার হাটবাজার তালিকা","Sadar upazila market list"),(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("jamalpur-sadar","rashidpur"): ([("এলাহী বাজার","Elahi Bazar")], [(SD,"সদর উপজেলার হাটবাজার তালিকা","Sadar upazila market list")], None),
 ("jamalpur-sadar","sahabajpur"): ([("পক্ষীমারী বাজার","Pokkhimari Bazar"),("গণেশপুর বাজার","Ganeshpur Bazar"),("বিয়ারা বাজার","Biara Bazar")], [(SD,"সদর উপজেলার হাটবাজার তালিকা","Sadar upazila market list")], None),
 ("jamalpur-sadar","sreepur"): ([("ভালুকা বাজার","Bhaluka Bazar"),("দড়িপাড়া বাজার","Doripara Bazar"),("শ্রীপুর কুমারিয়া বাজার","Sreepur Kumaria Bazar")], [(SD,"সদর উপজেলার হাটবাজার তালিকা","Sadar upazila market list"),(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("jamalpur-sadar","titpalla"): ([("কামালখান হাট","Kamalkhan Haat")], [(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("jamalpur-sadar","ghoradhap"): ([("ঘোড়াধাপ বাজার","Ghoradhap Bazar")], [(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("jamalpur-sadar","narundi"): ([("নরুন্দি বাজার","Norundi Bazar")], [(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("jamalpur-sadar","ranagachha"): ([("নান্দিনা বাজার","Nandina Bazar"),("মহেশপুর বাজার","Maheshpur Bazar")], [(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("jamalpur-sadar","banshchara"): ([("বাঁশচড়া বাজার","Banshchara Bazar"),("লাহিড়ীকান্দা বাজার","Lahirikanda Bazar")], [(DJ,"জেলা পোর্টালের হাটবাজার তালিকা","district portal market list")], None),
 ("madarganj","char-pakerdaha"): ([("তেঘরিয়া বাজার","Teghoria Bazar"),("ঝাড়কাটা বাজার","Jharkata Bazar"),("নব্যচর বাজার","Nabyachar Bazar")], [(MD,"হাটবাজার তালিকা","market list")], None),
 ("madarganj","karaichara"): ([("বিনোদটংগী","Binodtongi"),("মিলন বাজার","Milon Bazar"),("চর গুজামানিকা বাজার","Char Gujamanika Bazar"),("মহিষ বাথান বাজার","Mohish Bathan Bazar")], [(MD,"হাটবাজার তালিকা","market list")], None),
 ("madarganj","gunaritala"): ([("গুনারীতলা বাজার","Gunaritala Bazar"),("জোড়খালী বাজার","Jorekhali Bazar"),("জাংগালিয়া বাজার","Jangalia Bazar")], [(MD,"হাটবাজার তালিকা","market list")], None),
 ("madarganj","adarbhita"): ([("কয়ড়া বাজার","Koyra Bazar"),("গোলাবাড়ী বাজার","Golabari Bazar"),("বাজিতের পাড়া বাজার","Bajiter Para Bazar"),("মুকুন্দবাড়ী বাজার","Mukundabari Bazar"),("শ্যামগঞ্জ বাজার","Shyamganj Bazar")], [(MD,"হাটবাজার তালিকা","market list")], None),
 ("madarganj","sidhuli"): ([("রায়গঞ্জ বাজার","Raiganj Bazar")], [(MD,"হাটবাজার তালিকা","market list")], None),
 ("dewanganj","char-aomkhaoa"): ([("সানন্দবাড়ী","Sanandabari")], [(DW,"দেওয়ানগঞ্জ উপজেলার হাটবাজার তালিকা","Dewanganj upazila market list")], None),
 ("sarishabari","bhatara"): ([("ভাটারা হাট ও বাজার","Bhatara Haat and Bazar")], [(SB,"হাটবাজার তালিকা","market list")], None),
 ("sarishabari","pogaldigha"): ([("বয়ডা হাট ও বাজার","Boyda Haat and Bazar"),("কাবারিয়াবাড়ী হাট","Kabariabari Haat"),("তারাকান্দি বাজার","Tarakandi Bazar")], [(SB,"হাটবাজার তালিকা","market list")], None),
 ("sarishabari","doail"): ([("ডোয়াইল হাট","Doail Haat"),("চাঁপারকোনা হাট","Champarkona Haat")], [(SB,"হাটবাজার তালিকা","market list")], None),
 ("sarishabari","pingna"): ([("যমুনা হাট","Jamuna Haat"),("গোপালগঞ্জ হাট","Gopalganj Haat"),("পিংনা দৈনিক বাজার","Pingna Daily Bazar")], [(SB,"হাটবাজার তালিকা","market list")], None),
 ("sarishabari","satpoa"): ([("ঘোরা মারা (ঘোড়ামারা) বাজার","Ghoramara Bazar"),("চর আদ্রা বাংলা বাজার","Char Adra Bangla Bazar"),("চর জামিরা বাজার","Char Jamira Bazar"),("চর রৌহা বাজার","Char Rouha Bazar")], [(SP,"সাতপোয়া ইউনিয়ন পোর্টালের হাটবাজার তালিকা","Satpoa union portal market list")], None),
}
def block(key, lang):
    i = 0 if lang == "bn" else 1
    items, srcs, note = U[key]
    t = (("হাট-বাজার", "সরকারি পোর্টালের হাটবাজার তালিকায় এই ইউনিয়নের নামের পাশে থাকা নাম (ডিসেম্বর ২০২৬-এ দেখা):", "সূত্র") if lang == "bn" else
         ("Markets", "Names listed against this union on the government portal’s market list (checked December 2026):", "Source"))
    li = "".join(f"<li>{x[i]}</li>" for x in items)
    links = "; ".join(f'<a href="{u}" target="_blank" rel="noopener">{l[i]}</a>' for u, *l in [(s[0], s[1], s[2]) for s in srcs])
    n = f" {note[i]}" if note else ""
    return f'<div id="union-local"><h3>{t[0]}</h3><p>{t[1]}</p><ul>{li}</ul><p>{t[2]}: {links}{n}</p></div>'
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s): open(f, "w", encoding="utf-8", newline="").write(s)
for lang in ("bn", "en"):
    for (up, slug) in U:
        f = f"{lang}/union/{up}/{slug}/index.html"; s = read(f)
        if 'id="union-local"' not in s:
            assert s.count("</article>") == 1, f
            write(f, s.replace("</article>", block((up, slug), lang) + "</article>"))
    f = f"app-{lang}.js"; s = read(f)
    import re
    s = re.sub(r"function rojUnionX\(\)\{.*?\n\}\n", "", s, flags=re.S)
    data = {f"{k[0]}/{k[1]}": {l: block(k, l) for l in ("bn", "en")} for k in U}
    fn = ('function rojUnionX(){\n'
          '  var m=(location.hash||"").match(/^#\\/(?:(?:en|bn)\\/)?union\\/([a-z-]+\\/[a-z-]+)/);\n'
          f'  var v={json.dumps(data, ensure_ascii=False)};\n'
          '  var a=document.querySelector("#pageView article.article");\n'
          '  if(!m||!v[m[1]]||!a||document.getElementById("union-local"))return;\n'
          '  a.insertAdjacentHTML("beforeend",v[m[1]][ROJ_LANG==="en"?"en":"bn"]);\n}\n')
    assert s.count("var rojRouteOrig=route;") == 1
    s = s.replace("var rojRouteOrig=route;", fn + "var rojRouteOrig=route;", 1)
    if "rojUnionX();};" not in s:
        hook = "rojUnionI();};"
        assert s.count(hook) == 1, "run apply_dec22c_islampur.py first"
        s = s.replace(hook, "rojUnionI();rojUnionX();};")
    write(f, s)

