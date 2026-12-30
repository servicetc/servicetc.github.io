# -*- coding: utf-8 -*-
"""Water-heaters section: hub now, brand pages behind HEATER_BRANDS_LIVE.

Districts stay in areas.py. This module adds what areas.py deliberately does not:
a hub at /water-heaters/ and, when switched on, one page per brand per governorate.
"""
import areas

HEATER_BRANDS_LIVE = False

# her spelling first, the other spelling in parentheses, then the URL slug.
# ariston and technogas reuse their existing site slugs.
HEATER_BRANDS = [
 ("جونكر", "يونكرز", "junker"), ("فايلنت", "", "valiant"), ("فيرولي", "", "ferroli"),
 ("بومان", "", "boman"), ("كلاج", "كلوج", "klaj"), ("فيتو", "", "fito"),
 ("سيم", "", "seem"), ("شتيبل", "", "stiebel"), ("ثيرموفلو", "", "thermoflo"),
 ("كونترا", "كوينترا", "cointra"), ("اريستون", "", "ariston"), ("اولمبيك", "", "olympic"),
 ("تكنوجاز", "", "technogas"), ("انستا", "", "insta"), ("ناردي", "", "nardi"),
 ("سيمسان", "", "simsan"), ("فلايون", "", "flyon"), ("طومسون", "", "thomson"),
 ("هيت فلو", "", "heatflo"), ("اورا", "", "aura"), ("ليفون", "", "livon"),
 ("اتلانتيك", "", "atlantic"),
]
GOVS = [("cairo", "القاهرة"), ("giza", "الجيزة"), ("alexandria", "الإسكندرية")]
SLUG, AR, ICON = "water-heaters", "سخانات", "♨️"

# Content-gated brand pages: a heater brand page is emitted only when _content/heaters.json
# holds a written piece for that brand and governorate. No empty template pages (30 Dec ruling).
# HEATER_BRANDS_LIVE=True still forces every brand on, for a deliberate full build.
import os, json
_HB = set()
_hp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_content", "heaters.json")
if os.path.isfile(_hp):
    with open(_hp, encoding="utf-8") as _f:
        for _k in json.load(_f):
            _s = _k[:-5].split("/")
            if len(_s) == 3 and _s[0] == SLUG:
                _HB.add((_s[1], _s[2]))


def label(name, alias):
    return f"{name} ({alias})" if alias else name


def pages(g):
    page, box, chips, cards, ld, nav_for, others_foot = (g[k] for k in
        ("page", "box", "chips", "cards", "ld", "nav_for", "others_foot"))
    BASE, PHONE, esc, HUBC = g["BASE"], g["PHONE"], g["esc"], g["HUBC"]
    out = []
    for name, alias, bslug in (HEATER_BRANDS if HEATER_BRANDS_LIVE else [b for b in HEATER_BRANDS if any((b[2], g) in _HB for g, _ in GOVS)]):
        disp = label(name, alias)
        for gs, gn in GOVS:
            if not HEATER_BRANDS_LIVE and (bslug, gs) not in _HB:
                continue
            ip = [areas.pick(areas.INTRO[SLUG], gs, bslug, SLUG, 1),
                  areas.pick(areas.INTRO[SLUG], gs, bslug, SLUG, 2)]
            if ip[0] == ip[1]:
                ip = ip[:1]
            cl = areas.pick(areas.CLIM[SLUG][areas.CLS[gs]], gs, bslug, SLUG)
            parts = "".join(
                f'<div class="card" style="margin-top:10px"><h3>{esc(t)}</h3><p><b>ما هو العطل:</b> {esc(w)}</p>'
                f'<p><b>الأسباب المحتملة:</b> {esc(c)}</p><p><b>ماذا يشمل الفحص:</b> {esc(v)}</p></div>'
                for t, w, c, v in areas.rot(areas.FAULT[SLUG], ("hb", gs, bslug)))
            items = [(f"هل تغطون {gn}؟",
                      f"نعم، نستقبل طلبات صيانة {AR} {name} في {gn}. اتصل على {PHONE} واذكر منطقتك والعطل.")] \
                    + areas.rot(areas.FAQS[SLUG], ("hbq", gs, bslug))[:4]
            url = f"{BASE}/{SLUG}/{bslug}/{gs}.html"
            title = f"صيانة {AR} {disp} في {gn}"
            desc = f"صيانة {AR} {disp} في {gn}: فحص وتحديد العطل قبل تغيير أي قطعة. اتصل {PHONE}."
            body = (f'<div class="sum"><b>باختصار:</b> {esc(ip[0])} {esc(name)} من الماركات اللي بنشتغل عليها في {gn}.</div>'
                    + box(f"صيانة {AR} {disp} في {gn}",
                          "<p>" + esc(" ".join(ip)) + "</p><p>" + esc(cl) + "</p><p>"
                          + esc(f"اتصل على {PHONE} واذكر ماركة السخان والعطل ومنطقتك.") + "</p>")
                    + box(f"أشهر أعطال السخان {name} في {gn}", parts)
                    + box("خطوات الزيارة", cards([(t, d, None) for t, d in areas.VISIT]))
                    + box("محافظات تانية", chips([(f"صيانة {AR} {disp} في {gn2}",
                                                  f"{BASE}/{SLUG}/{bslug}/{gs2}.html")
                                                 for gs2, gn2 in GOVS if gs2 != gs]))
                    + box("ماركات تانية", chips([(label(n2, a2), f"{BASE}/{SLUG}/{b2}/{gs}.html")
                                                for n2, a2, b2 in HEATER_BRANDS if b2 != bslug]))
                    + box("روابط", f'<div class="chips"><a href="{BASE}/{SLUG}/">كل {AR}</a>'
                                   f'<a href="{BASE}/{SLUG}/cities/{gs}.html">صيانة {AR} في {gn}</a></div>')
                    + box("أسئلة شائعة", "".join(
                        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items)))
            out.append((f"{SLUG}/{bslug}/{gs}.html", url,
                        page(title, desc, url, HUBC, nav_for(), f"{disp} · {gn}", title, ip[0], ICON,
                             f"{AR} {name} في {gn}", body, ld(None, title, url, gn, items), others_foot())))
    url = f"{BASE}/{SLUG}/"
    title = f"صيانة {AR} في القاهرة والجيزة والإسكندرية"
    desc = f"صيانة {AR} داخل المنزل في القاهرة والجيزة والإسكندرية: ماركات ومناطق وأعطال. اتصل {PHONE}."
    body = (f'<div class="sum"><b>باختصار:</b> فحص وإصلاح {AR} داخل المنزل في القاهرة والجيزة والإسكندرية، '
            'مع تحديد العطل قبل تغيير أي قطعة.</div>'
            + box("المحافظات", chips([(f"صيانة {AR} في {gn}", f"{BASE}/{SLUG}/cities/{gs}.html")
                                     for gs, gn in GOVS]))
            + (box("الماركات", chips([(label(n, a), f"{BASE}/{SLUG}/{b}/cairo.html")
                                     for n, a, b in HEATER_BRANDS])) if HEATER_BRANDS_LIVE else "")
            + box("المناطق", chips([(f"{AR} في {n}", f"{BASE}/{SLUG}/cities/{gs}/{s}.html")
                                   for gs, gn in GOVS for s, n in areas.AREAS[gs]]))
            + box("روابط", f'<div class="chips"><a href="{BASE}/">الرئيسية</a></div>'))
    out.append((f"{SLUG}/index.html", url,
                page(title, desc, url, HUBC, nav_for(), f"{AR} · القاهرة والجيزة والإسكندرية", title,
                     f"صيانة {AR} في القاهرة والجيزة والإسكندرية", ICON, AR, body,
                     ld(None, title, url, "مصر", []), others_foot())))
    return out
