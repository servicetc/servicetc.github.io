#!/usr/bin/env python3
# Static site generator: one site per brand, one page per governorate.
import os, sys, json, html

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
BASE = "https://servicetc.github.io"
CENTER = "المركز الياباني لصيانة الأجهزة المنزلية"
PHONE = "01105078925"
PHONE_INTL = "201105078925"

BRANDS = [
    ("toshiba", "توشيبا", "Toshiba", "#d0021b", "#7a0010"),
    ("kiriazi", "كريازي", "Kiriazi", "#0b6e4f", "#063f2e"),
    ("fresh", "فريش", "Fresh", "#0a7cc2", "#064a73"),
    ("unionair", "يونيون إير", "Union Air", "#1b4fb8", "#0d2d6e"),
    ("alaska", "ألاسكا", "Alaska", "#0e8fa8", "#075866"),
    ("electrostar", "إلكتروستار", "Electrostar", "#e0600b", "#8a3600"),
    ("whitepoint", "وايت بوينت", "White Point", "#5b3fd1", "#32218a"),
    ("beko", "بيكو", "Beko", "#b86e00", "#6b3f00"),
    ("lg", "إل جي", "LG", "#a50034", "#5c001d"),
    ("samsung", "سامسونج", "Samsung", "#1428a0", "#0a1560"),
    ("bosch", "بوش", "Bosch", "#c8102e", "#6b0a19"),
    ("hitachi", "هيتاشي", "Hitachi", "#e60012", "#7a0009"),
    ("siemens", "سيمنس", "Siemens", "#00788a", "#00444f"),
    ("smeg", "سميج", "Smeg", "#9c1c2c", "#560f18"),
    ("ariston", "أريستون", "Ariston", "#c0392b", "#6e1f17"),
    ("ideal", "أيديال", "Ideal", "#0d6b9e", "#073e5c"),
    ("zanussi", "زانوسي", "Zanussi", "#1a5fb4", "#0e3468"),
    ("hoover", "هوفر", "Hoover", "#0f5c8c", "#08354f"),
    ("midea", "ميديا", "Midea", "#1b6ec2", "#0e3f70"),
    ("sharp", "شارب", "Sharp", "#c8102e", "#6b0a19"),
    ("westinghouse", "وستنجهاوس", "Westinghouse", "#8b1a1a", "#4a0e0e"),
    ("goldi", "جولدي", "Goldi", "#a8760a", "#5c4106"),
    ("aeg", "إيه إي جي", "AEG", "#2a4d8f", "#162a50"),
    ("kelvinator", "كلفينيتور", "Kelvinator", "#0b7a75", "#064643"),
    ("whirlpool", "ويرلبول", "Whirlpool", "#a87c00", "#5c4300"),
    ("whitewhale", "وايت ويل", "White Whale", "#2c7fb8", "#174563"),
    ("hisense", "هايسنس", "Hisense", "#0b7a3f", "#064524"),
    ("general-electric", "جنرال إلكتريك", "General Electric", "#0b5394", "#06315a"),
    ("universal", "يونيفرسال", "Universal", "#c2410c", "#6b2407"),
    ("tornado", "تورنيدو", "Tornado", "#d64500", "#7a2800"),
    ("carrier", "كاريير", "Carrier", "#0033a0", "#001f5c"),
    ("gree", "جري", "Gree", "#0090d7", "#005480"),
    ("york", "يورك", "York", "#b8232f", "#66131a"),
    ("power", "باور", "Power", "#e07a00", "#7a4300"),
    ("grand", "جراند", "Grand", "#7b1fa2", "#45115c"),
    ("bergen", "بيرجن", "Bergen", "#0d6b6b", "#063d3d"),
    ("koldair", "كولدير", "Koldair", "#8b0000", "#4d0000"),
    ("simfer", "سميفر", "Simfer", "#1f6f43", "#0f3d25"),
    ("glemgas", "جليم جاز", "Glem Gas", "#b00020", "#5c0011"),
    ("alba", "ألبا", "Alba", "#e65100", "#7a2b00"),
    ("franke", "فرانكي", "Franke", "#003b5c", "#001f31"),
    ("bompani", "بومباني", "Bompani", "#a3141f", "#570a10"),
    ("technogas", "تكنو جاز", "Techno Gas", "#0f766e", "#08403b"),
    ("magicchef", "ماجيك شيف", "Magic Chef", "#1d4ed8", "#102a75"),
    ("mrchef", "مستر شيف", "Mr Chef", "#b45309", "#5f2c05"),
    ("icook", "آي كوك", "iCook", "#0e7490", "#073d4b"),
    ("lofra", "لوفرا", "Lofra", "#7f1d1d", "#430f0f"),
    ("teka", "تكا", "Teka", "#1f2937", "#0b1220"),
    ("elica", "إليكا", "Elica", "#334155", "#161f2b"),
]


GOVS = [
    ("cairo", "القاهرة", ["مدينة نصر", "المعادي", "مصر الجديدة", "حلوان", "شبرا", "التجمع الخامس"]),
    ("giza", "الجيزة", ["الدقي", "المهندسين", "فيصل", "6 أكتوبر", "الشيخ زايد", "الهرم"]),
    ("alexandria", "الإسكندرية", ["سموحة", "ميامي", "العجمي", "المنتزه", "سيدي بشر", "برج العرب"]),
    ("qalyubia", "القليوبية", ["بنها", "شبرا الخيمة", "قليوب", "الخانكة", "العبور", "طوخ"]),
    ("sharqia", "الشرقية", ["الزقازيق", "العاشر من رمضان", "بلبيس", "منيا القمح", "أبو كبير", "فاقوس"]),
    ("dakahlia", "الدقهلية", ["المنصورة", "طلخا", "ميت غمر", "السنبلاوين", "أجا", "بلقاس"]),
    ("gharbia", "الغربية", ["طنطا", "المحلة الكبرى", "كفر الزيات", "زفتى", "سمنود", "بسيون"]),
    ("monufia", "المنوفية", ["شبين الكوم", "مدينة السادات", "منوف", "أشمون", "قويسنا", "الباجور"]),
    ("beheira", "البحيرة", ["دمنهور", "كفر الدوار", "رشيد", "إدكو", "أبو حمص", "كوم حمادة"]),
    ("kafr-el-sheikh", "كفر الشيخ", ["كفر الشيخ", "دسوق", "فوه", "بلطيم", "بيلا", "سيدي سالم"]),
    ("damietta", "دمياط", ["دمياط", "دمياط الجديدة", "رأس البر", "فارسكور", "كفر سعد", "الزرقا"]),
    ("port-said", "بورسعيد", ["بورفؤاد", "حي الشرق", "حي العرب", "حي الضواحي", "حي المناخ", "حي الزهور"]),
    ("ismailia", "الإسماعيلية", ["الإسماعيلية", "القنطرة", "فايد", "التل الكبير", "القصاصين", "أبو صوير"]),
    ("suez", "السويس", ["السويس", "الأربعين", "فيصل", "عتاقة", "الجناين", "عين السخنة"]),
    ("north-sinai", "شمال سيناء", ["العريش", "الشيخ زويد", "رفح", "بئر العبد", "الحسنة", "نخل"]),
    ("south-sinai", "جنوب سيناء", ["شرم الشيخ", "دهب", "طور سيناء", "نويبع", "سانت كاترين", "رأس سدر"]),
    ("fayoum", "الفيوم", ["الفيوم", "سنورس", "إطسا", "طامية", "يوسف الصديق", "إبشواي"]),
    ("beni-suef", "بني سويف", ["بني سويف", "الواسطى", "ناصر", "إهناسيا", "ببا", "الفشن"]),
    ("minya", "المنيا", ["المنيا", "ملوي", "مغاغة", "بني مزار", "سمالوط", "أبو قرقاص"]),
    ("assiut", "أسيوط", ["أسيوط", "ديروط", "منفلوط", "القوصية", "أبنوب", "أبوتيج"]),
    ("sohag", "سوهاج", ["سوهاج", "جرجا", "أخميم", "طهطا", "المراغة", "المنشأة"]),
    ("qena", "قنا", ["قنا", "نجع حمادي", "دشنا", "قوص", "أبوتشت", "فرشوط"]),
    ("luxor", "الأقصر", ["الأقصر", "إسنا", "أرمنت", "الطود", "البياضية", "القرنة"]),
    ("aswan", "أسوان", ["أسوان", "كوم أمبو", "إدفو", "دراو", "نصر النوبة", "أبو سمبل"]),
    ("red-sea", "البحر الأحمر", ["الغردقة", "سفاجا", "القصير", "مرسى علم", "رأس غارب", "الجونة"]),
    ("new-valley", "الوادي الجديد", ["الخارجة", "الداخلة", "الفرافرة", "باريس", "بلاط", "موط"]),
    ("matrouh", "مطروح", ["مرسى مطروح", "الحمام", "العلمين", "الضبعة", "سيدي براني", "سيوة"]),
]

APPLIANCES = [
    ("🧊", "ثلاجات وديب فريزر", "إصلاح عدم التبريد، تسريب الغاز، أعطال الكمبروسر والترموستات وتكوّن الثلج."),
    ("🧺", "غسالات أوتوماتيك", "أعطال السحب والعصر والموتور والبوردة وتسريب المياه ورسائل الخطأ."),
    ("❄️", "تكييفات", "شحن فريون، تنظيف وصيانة دورية، إصلاح الكمبروسر والمروحة وأعطال البوردة."),
    ("🍽️", "غسالات أطباق", "حل مشاكل التصريف والتسخين والرش وعدم بدء الدورة."),
    ("🔥", "بوتاجازات وأفران", "صيانة الشعلات والمحابس والإشعال والفرن والترموستات وأنظمة الأمان."),
    ("🌀", "نشافات ملابس", "إصلاح التسخين والدوران وفلتر الهواء وأعطال الحساسات."),
    ("🍲", "ميكروويف وأجهزة مطبخ", "إصلاح الميكروويف والشفاطات وصانعات الثلج وأجهزة المطبخ."),
    ("🚿", "سخانات", "تغيير السخان وصيانة الريزستانس والترموستات ومنع التسريب."),
]

STEPS = [
    ("١", "اتصل أو راسلنا", "كلمنا على الرقم أو واتساب واشرح العطل واسم الجهاز وموديله."),
    ("٢", "تحديد الموعد", "نحدد معك موعد زيارة الفني في منطقتك."),
    ("٣", "الفحص والإصلاح", "الفني يفحص الجهاز ويعرّفك بالعطل والتكلفة قبل بدء الإصلاح."),
]

CSS = """
:root{--c:%(c)s;--d:%(d)s;--bg:#f6f7fb;--tx:#1b1f2a;--mu:#5b6275}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:'Cairo','Segoe UI',Tahoma,Arial,sans-serif;background:var(--bg);color:var(--tx);line-height:1.8;padding-bottom:70px}
a{color:inherit;text-decoration:none}
.wrap{max-width:1100px;margin:0 auto;padding:0 18px}
header{background:#fff;border-bottom:1px solid #e6e8f0;position:sticky;top:0;z-index:20}
.hd{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 0}
.logo{font-weight:800;font-size:1.05rem;color:var(--d)}
.logo small{display:block;font-weight:600;color:var(--mu);font-size:.72rem}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--c);color:#fff;padding:10px 20px;border-radius:999px;font-weight:700;border:0;cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.15)}
.btn.alt{background:#fff;color:var(--d);box-shadow:none;border:2px solid #fff}
.btn.wa{background:#1fa855}
.hero{background:linear-gradient(135deg,var(--d),var(--c));color:#fff;padding:56px 0 64px;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;inset:auto -80px -120px auto;width:340px;height:340px;border-radius:50%%;background:rgba(255,255,255,.08)}
.hero h1{font-size:clamp(1.7rem,4.5vw,2.8rem);line-height:1.4;font-weight:800;margin-bottom:12px}
.hero p{max-width:640px;font-size:1.08rem;opacity:.95;margin-bottom:24px}
.cta{display:flex;flex-wrap:wrap;gap:12px}
.badges{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.badges span{background:rgba(255,255,255,.16);padding:6px 14px;border-radius:999px;font-size:.9rem}
section{padding:46px 0}
h2{font-size:1.6rem;color:var(--d);margin-bottom:6px;font-weight:800}
.sub{color:var(--mu);margin-bottom:24px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px}
.card{background:#fff;border-radius:16px;padding:20px;box-shadow:0 4px 16px rgba(20,30,60,.06);border:1px solid #eceef5}
.card .ic{font-size:1.8rem}
.card h3{font-size:1.05rem;margin:6px 0 4px;color:var(--d)}
.card p{color:var(--mu);font-size:.93rem}
.steps .card{position:relative;padding-top:34px}
.steps .n{position:absolute;top:-16px;right:18px;width:38px;height:38px;border-radius:50%%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800}
.govs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.govs a{background:#fff;border:1px solid #e3e6ef;border-radius:12px;padding:10px 12px;text-align:center;font-weight:600;transition:.15s}
.govs a:hover,.govs a.cur{background:var(--c);color:#fff;border-color:var(--c)}
.areas{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.areas span{background:#fff;border:1px solid #e3e6ef;border-radius:999px;padding:4px 14px;font-size:.92rem}
details{background:#fff;border:1px solid #e6e8f0;border-radius:12px;padding:14px 18px;margin-bottom:10px}
summary{font-weight:700;cursor:pointer;color:var(--d)}
details p{margin-top:8px;color:var(--mu)}
.band{background:var(--d);color:#fff;text-align:center;padding:44px 0}
.band h2{color:#fff}
.band .cta{justify-content:center;margin-top:16px}
footer{background:#10131c;color:#b9bfd0;padding:30px 0;font-size:.88rem}
footer a{color:#fff;text-decoration:underline}
footer .brands{display:flex;flex-wrap:wrap;gap:8px 16px;margin:10px 0 14px}
.bar{position:fixed;bottom:0;right:0;left:0;background:#fff;border-top:1px solid #e0e3ec;display:flex;gap:10px;padding:10px 14px;z-index:30}
.bar a{flex:1;text-align:center;padding:11px;border-radius:12px;font-weight:700;color:#fff;background:var(--c)}
.bar a.w{background:#1fa855}
.crumb{font-size:.88rem;opacity:.9;margin-bottom:10px}
@media(min-width:760px){.bar{display:none}body{padding-bottom:0}}
"""


def esc(s):
    return html.escape(s, quote=True)


def head(title, desc, url, brand, extra=""):
    b = brand
    css = CSS % {"c": b[3], "d": b[4]}
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="{b[3]}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_EG">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style>
{extra}
</head>
<body>
"""


def header(brand):
    return f"""<header><div class="wrap hd">
<a class="logo" href="./">{CENTER}<small>صيانة {brand[1]} · {brand[2]}</small></a>
<a class="btn" href="tel:{PHONE}">📞 {PHONE}</a>
</div></header>
"""


def bar():
    return f"""<div class="bar"><a href="tel:{PHONE}">📞 اتصل الآن</a><a class="w" href="https://wa.me/{PHONE_INTL}">واتساب</a></div>
"""


def footer(brand, cur_slug=None):
    links = " ".join(
        f'<a href="{BASE}/{b[0]}/">{b[1]}</a>' for b in BRANDS if b[0] != brand[0]
    )
    return f"""<footer><div class="wrap">
<strong style="color:#fff">{CENTER}</strong><br>
للتواصل والحجز: <a href="tel:{PHONE}">{PHONE}</a> · <a href="https://wa.me/{PHONE_INTL}">واتساب</a> · <a href="{BASE}/">الموقع الرئيسي</a>
<div class="brands"><span>صيانة ماركات أخرى:</span> {links}</div>
<p>إخلاء مسؤولية: {CENTER} مركز صيانة مستقل ولا يمثل شركة {brand[1]} ولا يُعد وكيلاً رسمياً لها. اسم {brand[1]} و{brand[2]} علامتان تجاريتان لأصحابهما ويُذكران هنا لتوضيح نوع الأجهزة التي نقوم بصيانتها فقط.</p>
</div></footer>
"""


def govs_grid(brand, cur=None):
    out = ['<div class="govs">']
    for slug, name, _ in GOVS:
        cls = ' class="cur"' if slug == cur else ""
        out.append(f'<a{cls} href="{BASE}/{brand[0]}/{slug}.html">{name}</a>')
    out.append("</div>")
    return "\n".join(out)


def services():
    return '<div class="grid">' + "".join(
        f'<div class="card"><div class="ic">{i}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
        for i, t, d in APPLIANCES
    ) + "</div>"


def steps():
    return '<div class="grid steps">' + "".join(
        f'<div class="card"><div class="n">{n}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for n, t, d in STEPS
    ) + "</div>"


def cta(white=True):
    return f'<div class="cta"><a class="btn alt" href="tel:{PHONE}">📞 اتصل: {PHONE}</a><a class="btn wa" href="https://wa.me/{PHONE_INTL}">💬 واتساب</a></div>'


def faq_items(brand, place):
    b = brand[1]
    return [
        (f"هل تقومون بصيانة أجهزة {b} في {place}؟",
         f"نعم، نستقبل طلبات صيانة أجهزة {b} المنزلية في {place}. اتصل على {PHONE} واذكر نوع الجهاز والعطل لنحدد معك موعد الزيارة."),
        (f"هل أنتم الوكيل الرسمي لـ {b}؟",
         f"لا، نحن مركز صيانة مستقل ولا نمثل شركة {b}. نقدم خدمة الفحص والإصلاح لأجهزتها بواسطة فنيين متخصصين."),
        ("كيف أحجز زيارة الفني؟",
         f"اتصل على {PHONE} أو راسلنا على واتساب بنوع الجهاز والموديل ووصف العطل وعنوانك، وسنحدد لك الموعد."),
        ("هل أعرف تكلفة الإصلاح قبل البدء؟",
         "الفني يفحص الجهاز أولاً ويشرح لك العطل والتكلفة المتوقعة، ولا يبدأ الإصلاح إلا بموافقتك."),
    ]


def faq_html(items):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items)


def jsonld(brand, name, url, area, items):
    biz = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "name": f"{CENTER} - صيانة {brand[1]}",
        "url": url,
        "telephone": "+2" + PHONE,
        "areaServed": area,
        "description": f"صيانة أجهزة {brand[1]} المنزلية في {area}.",
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items
        ],
    }
    return ('<script type="application/ld+json">' + json.dumps(biz, ensure_ascii=False) + "</script>\n"
            '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + "</script>")


def home(brand):
    slug, ar, en = brand[0], brand[1], brand[2]
    url = f"{BASE}/{slug}/"
    title = f"صيانة {ar} في جميع محافظات مصر | {CENTER}"
    desc = f"صيانة أجهزة {ar} ({en}) المنزلية: ثلاجات، غسالات، تكييفات وأكثر في كل محافظات مصر. اتصل {PHONE} لحجز زيارة الفني."
    items = faq_items(brand, "محافظتك")
    h = head(title, desc, url, brand, jsonld(brand, title, url, "مصر", items))
    h += header(brand)
    h += f"""<div class="hero"><div class="wrap">
<h1>صيانة {ar} في جميع محافظات مصر</h1>
<p>فنيون متخصصون في فحص وإصلاح أجهزة {ar} المنزلية. اختر محافظتك أو اتصل بنا مباشرة لحجز زيارة الفني.</p>
{cta()}
<div class="badges"><span>✔ تغطية كل المحافظات</span><span>✔ فحص قبل الإصلاح</span><span>✔ قطع غيار مناسبة</span><span>✔ فنيون متخصصون</span></div>
</div></div>
<section><div class="wrap"><h2>الأجهزة التي نقوم بصيانتها</h2><p class="sub">نصلح أجهزة {ar} المنزلية الشائعة بأنواعها.</p>{services()}</div></section>
<section style="background:#fff"><div class="wrap"><h2>خطوات بسيطة للحصول على الخدمة</h2><p class="sub">من الاتصال حتى إصلاح الجهاز.</p>{steps()}</div></section>
<section><div class="wrap"><h2>اختر محافظتك</h2><p class="sub">خدمة صيانة {ar} في 27 محافظة.</p>{govs_grid(brand)}</div></section>
<section style="background:#fff"><div class="wrap"><h2>أسئلة شائعة</h2><p class="sub">&nbsp;</p>{faq_html(items)}</div></section>
<div class="band"><div class="wrap"><h2>جهاز {ar} لديك متعطل؟</h2><p>اتصل الآن واذكر نوع الجهاز والعطل.</p>{cta()}</div></div>
"""
    h += footer(brand) + bar() + "</body></html>\n"
    return h


def gov_page(brand, g, idx):
    slug, ar, en = brand[0], brand[1], brand[2]
    gslug, gname, areas = g
    url = f"{BASE}/{slug}/{gslug}.html"
    title = f"صيانة {ar} في {gname} | {CENTER}"
    desc = f"صيانة أجهزة {ar} في {gname}: ثلاجات وغسالات وتكييفات وبوتاجازات. نخدم {'، '.join(areas[:4])} وباقي مناطق {gname}. اتصل {PHONE}."
    items = faq_items(brand, gname)
    h = head(title, desc, url, brand, jsonld(brand, title, url, gname, items))
    h += header(brand)
    near = [GOVS[(idx + k) % len(GOVS)] for k in (1, 2, 3, 4)]
    near_links = " · ".join(f'<a style="text-decoration:underline" href="{BASE}/{slug}/{n[0]}.html">صيانة {ar} في {n[1]}</a>' for n in near)
    h += f"""<div class="hero"><div class="wrap">
<div class="crumb"><a href="{BASE}/{slug}/">صيانة {ar}</a> › {gname}</div>
<h1>صيانة {ar} في {gname}</h1>
<p>هل جهاز {ar} لديك في {gname} متعطل؟ نوفر لك فنياً متخصصاً لفحص الجهاز وإصلاحه. اتصل بنا واذكر منطقتك لنحدد موعد الزيارة.</p>
{cta()}
<div class="badges"><span>📍 {gname}</span><span>✔ فحص قبل الإصلاح</span><span>✔ فنيون متخصصون</span></div>
</div></div>
<section><div class="wrap"><h2>مناطق الخدمة في {gname}</h2><p class="sub">نستقبل طلبات صيانة {ar} في {gname} ومنها:</p>
<div class="areas">{''.join(f'<span>{esc(a)}</span>' for a in areas)}<span>وباقي مناطق {gname}</span></div></div></section>
<section style="background:#fff"><div class="wrap"><h2>أجهزة {ar} التي نصلحها في {gname}</h2><p class="sub">أعطال شائعة نتعامل معها يومياً.</p>{services()}</div></section>
<section><div class="wrap"><h2>كيف نخدمك في {gname}</h2><p class="sub">ثلاث خطوات فقط.</p>{steps()}</div></section>
<section style="background:#fff"><div class="wrap"><h2>أسئلة شائعة عن صيانة {ar} في {gname}</h2><p class="sub">&nbsp;</p>{faq_html(items)}</div></section>
<section><div class="wrap"><h2>صيانة {ar} في باقي المحافظات</h2><p class="sub">{near_links}</p>{govs_grid(brand, gslug)}</div></section>
<div class="band"><div class="wrap"><h2>احجز صيانة {ar} في {gname} الآن</h2><p>اتصل على {PHONE} أو راسلنا على واتساب.</p>{cta()}</div></div>
"""
    h += footer(brand, gslug) + bar() + "</body></html>\n"
    return h


def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)


def main():
    urls = [BASE + "/"]
    for b in BRANDS:
        write(os.path.join(OUT, b[0], "index.html"), home(b))
        urls.append(f"{BASE}/{b[0]}/")
        for i, g in enumerate(GOVS):
            write(os.path.join(OUT, b[0], g[0] + ".html"), gov_page(b, g, i))
            urls.append(f"{BASE}/{b[0]}/{g[0]}.html")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write(os.path.join(OUT, "sitemap.xml"), sm)
    print(len(urls), "urls")


main()
