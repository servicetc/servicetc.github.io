#!/usr/bin/env python3
# Static site generator: one site per brand, one page per governorate.
import os, sys, json, html, re

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import water_coolers
import heaters
import areas

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
BASE = "https://servicetc.github.io"
PHONE = "01105078925"
SLOGAN = "صيانة احترافية"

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
    ("candy", "كاندي", "Candy", "#c8102e", "#6b0a19"),
    ("haier", "هاير", "Haier", "#0b5394", "#06315a"),
    ("panasonic", "باناسونيك", "Panasonic", "#0b4ea2", "#062a5c"),
    ("electrolux", "اليكترولوكس", "Electrolux", "#041e42", "#02112a"),
    ("dihai", "دايو", "Daewoo", "#0f766e", "#08433e"),
    ("ecomatic", "ايكوماتيك", "Ecomatic", "#1b5e20", "#0d3311"),
    ("ichef", "اي شيف", "iChef", "#b8232f", "#66131a"),
    ("smalfik", "سمالفيك", "Smalfik", "#0b5394", "#06315a"),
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


def S(s): return s.split()
BMAP = {b[0]: b for b in BRANDS}

# brands that exist only as pages built from a _content fragment (no template tree, no sitemap churn)
_extra_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_content", "brands-extra.json")
if os.path.isfile(_extra_p):
    with open(_extra_p, encoding="utf-8") as _f:
        for _s, _v in json.load(_f).items():
            if _s not in BMAP:
                BMAP[_s] = (_s, _v.get("ar", _s), _v.get("latin", _s), _v.get("c1", "#0d4f8b"), _v.get("c2", "#082f55"))
GMAP = {g[0]: g for g in GOVS}

FR = S("toshiba kiriazi fresh unionair alaska electrostar whitepoint beko lg samsung bosch hitachi siemens ariston ideal zanussi hoover midea sharp westinghouse goldi aeg kelvinator whirlpool whitewhale hisense general-electric universal tornado smeg candy haier panasonic electrolux dihai")
WM = S("toshiba kiriazi fresh unionair alaska electrostar whitepoint beko lg samsung bosch hitachi siemens ariston ideal zanussi hoover midea sharp westinghouse aeg whirlpool whitewhale hisense general-electric universal tornado smeg candy haier panasonic electrolux dihai")
CK = S("kiriazi fresh unionair alaska whitepoint beko bosch siemens smeg ariston ideal zanussi midea goldi aeg whirlpool whitewhale universal tornado power grand bergen koldair simfer glemgas alba franke bompani technogas magicchef mrchef icook lofra teka general-electric westinghouse lagermania royal-gas hans elba")

# slug, hub name, singular, icon, brands, hero text, faults [(title, text)]
APPS = [
 ("fridges", "ثلاجات", "الثلاجة", "🧊", FR,
  "فحص وإصلاح الثلاجات داخل المنزل، مع تحديد سبب العطل قبل تغيير أي قطعة.",
  [("الثلاجة لا تبرد", "الثلاجة تعمل لكن التبريد ضعيف أو معدوم. السبب قد يكون في الكمبروسر أو الترموستات أو الغاز."),
   ("تكوّن ثلج زائد", "تراكم الثلج في الفريزر أو خلف الرفوف بسبب أعطال التهوية أو سخان إذابة الثلج."),
   ("مية بتنقط", "مية تحت الثلاجة أو داخلها بسبب انسداد مجرى التصريف أو الجوان."),
   ("صوت عالٍ", "طنين أو اهتزاز عند عمل الكمبروسر أو المروحة."),
   ("الكمبروسر لا يعمل", "الثلاجة صامتة تماماً أو تفصل وتعمل بشكل متكرر."),
   ("نقص في الغاز", "ضعف التبريد التدريجي مع احتمال وجود نقص في الغاز في الدائرة.")]),
 ("washing-machines", "غسالات", "الغسالة", "🧺", WM,
  "فحص وإصلاح الغسالات الأوتوماتيك داخل المنزل، مع تحديد العطل بدقة قبل الإصلاح.",
  [("الغسالة لا تعصر", "الغسيل يبقى مبللاً بسبب الموتور أو الحزام أو البوردة."),
   ("الغسالة لا تصرف المياه", "المياه تبقى في الحوض بسبب طلمبة التصريف أو الفلتر."),
   ("مية بتنقط", "مية خارج الغسالة من الباب أو الخراطيم أو الحوض."),
   ("لا تسحب المياه", "الغسالة لا تملأ بسبب الصمام أو الخراطيم أو الحساس."),
   ("اهتزاز وصوت عالٍ", "حركة قوية أثناء العصر بسبب الرولمان أو الصدمات."),
   ("رسائل خطأ على الشاشة", "ظهور كود خطأ وتوقف البرنامج بسبب الحساسات أو البوردة.")]),
 ("cookers", "بوتاجازات", "البوتاجاز", "🔥", CK,
  "فحص وإصلاح البوتاجازات والأفران داخل المنزل بأمان وبعد تحديد العطل.",
  [("الشعلة لا تشتعل", "الولاعة أو البوجيه أو المحبس لا يعمل كما ينبغي."),
   ("لهب ضعيف أو غير منتظم", "انسداد في الشعلات أو مشكلة في وصلة الغاز."),
   ("الفرن لا يسخن", "عطل في السخان أو الترموستات أو صمام الغاز."),
   ("الإشعال الكهربائي", "عدم خروج شرارة أو استمرارها."),
   ("المحابس", "صعوبة في الدوران أو قفل مش محكم."),
   ("أنظمة الأمان", "الفرن أو الشعلة تنطفئ بعد الإشعال بسبب حساس اللهب.")]),
]

AC = S("carrier gree york midea sharp lg samsung toshiba fresh unionair tornado hisense koldair kelvinator whitewhale universal hitachi zanussi")
OV = S("bosch siemens ariston zanussi beko aeg smeg teka franke bompani simfer glemgas technogas lofra whirlpool fresh unionair kiriazi whitepoint ideal goldi electrostar")
MW = S("lg samsung sharp toshiba midea bosch siemens beko fresh unionair kiriazi tornado zanussi hitachi whirlpool aeg smeg teka hisense ariston electrostar whitepoint magicchef general-electric")
NOGOV = {"ac", "ovens", "microwaves"}
# brands whose appliance pages exist only where a written piece does (no empty templates)
CONTENT_GATED = {"lagermania", "royal-gas", "hans", "elba"}
APPS += [
 ("ac", "تكييفات", "التكييف", "❄️", AC,
  "فحص وصيانة وإصلاح التكييفات داخل المنزل، مع تحديد العطل قبل أي تغيير.",
  [("التكييف لا يبرد", "الهواء يخرج دافئاً أو ضعيفاً بسبب نقص الفريون أو الكمبروسر أو الفلاتر."),
   ("مية بتنقط من الوحدة الداخلية", "نقط مياه من التكييف بسبب انسداد مجرى التصريف أو اتساخ الوحدة."),
   ("شحن الفريون", "ضعف التبريد التدريجي مع احتمال وجود نقص في الغاز في الدائرة."),
   ("صوت عالٍ أو اهتزاز", "ضوضاء من المروحة أو الكمبروسر أو الوحدة الخارجية."),
   ("التكييف لا يعمل", "عدم التشغيل بسبب البوردة أو الريموت أو مشكلة كهربائية."),
   ("التنظيف والصيانة الدورية", "تنظيف الفلاتر والوحدتين لتحسين التبريد وتقليل الأعطال.")]),
 ("ovens", "أفران", "الفرن", "♨️", OV,
  "فحص وإصلاح الأفران الغاز والكهرباء والمدمجة داخل المنزل بعد تحديد العطل.",
  [("الفرن لا يسخن", "عطل في السخان أو الترموستات أو صمام الغاز."),
   ("الحرارة غير منتظمة", "تسخين زائد أو ناقص بسبب الحساس أو الترموستات."),
   ("الإشعال", "الولاعة أو البوجيه لا يعمل أو يتأخر في الإشعال."),
   ("الباب والجوان", "فقد الحرارة من الباب بسبب الجوان أو المفصلات."),
   ("المروحة", "مروحة الفرن لا تدور أو تصدر صوتاً."),
   ("لوحة التحكم والمؤقت", "الأزرار أو الشاشة أو المؤقت لا يستجيب.")]),
 ("microwaves", "ميكروويف", "الميكروويف", "📡", MW,
  "فحص وإصلاح أجهزة الميكروويف داخل المنزل بعد تحديد العطل.",
  [("الميكروويف لا يسخن", "الجهاز يعمل ولا يسخن الطعام بسبب المجنيترون أو المكثف أو الدايود."),
   ("الطبق لا يدور", "عطل في موتور الطبق أو القاعدة."),
   ("الباب لا يغلق", "عطل في مفصلات الباب أو مفاتيح الأمان."),
   ("شرارة داخل الجهاز", "شرارة داخل الميكروويف بسبب اتساخ أو تلف الغطاء الداخلي."),
   ("لوحة التحكم", "الأزرار أو الشاشة لا تستجيب."),
   ("الجهاز لا يعمل", "عطل في الفيوز أو البوردة.")]),
]
HUBC = ("#0d4f8b", "#082f55")

CSS2 = """
:root{--c:%(c)s;--d:%(d)s;--bg:#f3f5fa;--tx:#1b1f2a;--mu:#586075}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Cairo','Segoe UI',Tahoma,Arial,sans-serif;background:var(--bg);color:var(--tx);line-height:1.9;padding-bottom:64px}
a{color:inherit;text-decoration:none}
.wrap{max-width:1040px;margin:0 auto;padding:0 16px}
.top{background:var(--d);border-bottom:3px solid var(--c);position:sticky;top:0;z-index:20}
.top .in{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0}
.top .nm{color:#fff;font-weight:800;font-size:1.2rem}
.top nav{display:none;gap:18px;color:#fff;font-weight:600;font-size:.95rem}
.pill{display:inline-flex;align-items:center;gap:8px;background:var(--c);color:#fff;padding:8px 18px;border-radius:999px;font-weight:800;box-shadow:0 4px 12px rgba(0,0,0,.2)}
.hero{background:#fff;border-bottom:1px solid #e3e6ef;padding:28px 0}
.hero .in{display:grid;gap:24px;align-items:center}
.art{min-height:200px;border-radius:18px;background:linear-gradient(135deg,var(--d),var(--c));display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;box-shadow:0 8px 24px rgba(0,0,0,.14);padding:20px;text-align:center}
.art .big{font-size:4.6rem;line-height:1.1}
.art .t{font-weight:800;font-size:1.15rem;margin-top:6px}
.art .ph{margin-top:10px;background:rgba(255,255,255,.18);border-radius:999px;padding:4px 16px;font-weight:700}
.tag{display:inline-block;border:1px solid var(--c);color:var(--d);background:#f7f9fd;border-radius:999px;padding:3px 14px;font-weight:700;font-size:.88rem}
h1{font-size:clamp(1.5rem,4vw,2.2rem);line-height:1.5;color:var(--d);font-weight:800;margin:10px 0}
.lead{color:var(--mu);font-size:1.02rem;margin-bottom:18px}
.btns{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 24px;border-radius:999px;font-weight:800;background:var(--c);color:#fff;box-shadow:0 6px 16px rgba(0,0,0,.16)}
.btn.o{background:#fff;color:var(--d);border:2px solid var(--d);box-shadow:none}
main{padding:22px 0 10px}
.sum{background:#fff;border-radius:14px;border-inline-start:5px solid var(--d);padding:16px 20px;margin-bottom:16px;box-shadow:0 2px 10px rgba(20,30,60,.05)}
.sum b{color:var(--c)}
.box{background:#fff;border-radius:16px;border:1px solid #e6e9f2;padding:22px;margin-bottom:16px;box-shadow:0 2px 10px rgba(20,30,60,.04)}
.box h2{font-size:1.35rem;color:var(--d);font-weight:800;display:inline-block;border-bottom:3px solid var(--c);padding-bottom:2px;margin-bottom:12px}
.box p{color:var(--mu)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin-top:10px}
.card{background:#f8f9fd;border:1px solid #e4e7f1;border-radius:14px;padding:14px 16px;display:block}
.card h3{font-size:1rem;color:var(--d);margin-bottom:2px}
.card p{font-size:.9rem;color:var(--mu)}
a.card:hover,.chips a:hover{border-color:var(--c);box-shadow:0 4px 14px rgba(0,0,0,.08)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.chips span,.chips a{background:#f8f9fd;border:1px solid #dfe3ee;border-radius:999px;padding:4px 14px;font-size:.92rem;color:var(--tx)}
.chips a.cur{background:var(--c);color:#fff;border-color:var(--c)}
details{background:#f8f9fd;border:1px solid #e4e7f1;border-radius:12px;padding:12px 16px;margin-top:8px}
summary{font-weight:700;color:var(--d);cursor:pointer}
details p{margin-top:6px}
.crumb{font-size:.86rem;color:var(--mu);margin-bottom:8px}
.crumb a{text-decoration:underline}
.cl{background:var(--d);color:#fff;border-radius:16px;text-align:center;padding:26px 16px;margin-bottom:16px}
.cl h2{color:#fff;border:0;margin:0 0 8px}
.cl .btn{background:#fff;color:var(--d)}
footer{background:#10131c;color:#b9bfd0;padding:24px 0 30px;font-size:.9rem}
footer a{color:#fff}
footer .chips a{background:transparent;border-color:#3a4052;color:#dfe3ee}
.bar{position:fixed;bottom:0;right:0;left:0;z-index:30;background:var(--c);display:flex}
.bar a{flex:1;text-align:center;color:#fff;font-weight:800;padding:15px 10px;font-size:1.05rem}
@media(min-width:800px){.hero .in{grid-template-columns:1fr 1.3fr}.top nav{display:flex}}
@media(min-width:800px){.bar a{font-size:1rem;padding:11px}}
"""

def esc(s): return html.escape(s, quote=True)

def tel(label=None):
    return f'<a class="pill" href="tel:{PHONE}">📞 {label or PHONE}</a>'

def page(title, desc, url, colors, nav, tag, h1, lead, icon, icon_t, body, ld="", foot_links=""):
    css = CSS2 % {"c": colors[0], "d": colors[1]}
    navh = "".join(f'<a href="{u}">{t}</a>' for t, u in nav)
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="{colors[1]}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_EG">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style>
{ld}
</head>
<body>
<div class="top"><div class="wrap in"><a class="nm" href="{BASE}/">صيانة الأجهزة المنزلية</a><nav>{navh}</nav>{tel()}</div></div>
<div class="hero"><div class="wrap in">
<div class="art"><div class="big">{icon}</div><div class="t">{esc(icon_t)}</div><div class="ph">📞 {PHONE}</div></div>
<div><span class="tag">📍 {esc(tag)}</span><h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p>
<div class="btns"><a class="btn" href="tel:{PHONE}">📞 احجز زيارة الفني</a><a class="btn o" href="#more">اكتشف المزيد ↓</a></div></div>
</div></div>
<main id="more"><div class="wrap">
{body}
<div class="cl"><h2>اتصل الآن لحجز زيارة الفني</h2><a class="btn" href="tel:{PHONE}">📞 {PHONE}</a></div>
</div></main>
<footer><div class="wrap">للتواصل والحجز: <a href="tel:{PHONE}">{PHONE}</a>
<div class="chips">{foot_links}</div></div></footer>
<div class="bar"><a href="tel:{PHONE}">📞 اتصل الآن {PHONE}</a></div>
</body></html>
"""

def box(h2, inner): return f'<div class="box"><h2>{esc(h2)}</h2>{inner}</div>'
def chips(items, cur=None):
    out = []
    for t, u in items:
        c = ' class="cur"' if u == cur else ""
        out.append('<a%s href="%s">%s</a>' % (c, u, esc(t)))
    return '<div class="chips">' + "".join(out) + "</div>"
def cards(items):
    return '<div class="grid">' + "".join(
        (f'<a class="card" href="{u}"><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' if u else f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>') for t, d, u in items) + "</div>"

def faq(brand, place, app=None):
    b = brand[1]; a = app or "أجهزة"
    items = [
     (f"هل تقومون بصيانة {a} {b} في {place}؟", f"نعم، نستقبل طلبات صيانة {a} {b} في {place}. اتصل على {PHONE} واذكر العطل والموديل لنحدد موعد الزيارة."),
     (f"هل أنتم تابعون لشركة {b}؟", f"لا، إحنا ورشة صيانة مستقلة ومبنمثلش الشركة."),
     ("كيف أحجز زيارة الفني؟", f"اتصل على {PHONE} واذكر نوع الجهاز والموديل ووصف العطل وعنوانك، وسنحدد لك الموعد."),
     ("هل يتم الإصلاح داخل المنزل؟", "نعم، الفني يأتي إلى موقع الجهاز ويفحصه ويحدد العطل أولاً."),
    ]
    html_ = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a_)}</p></details>" for q, a_ in items)
    return items, box("أسئلة شائعة", html_)

def ld(brand, name, url, area, items):
    biz = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": name, "url": url, "telephone": "+2" + PHONE, "areaServed": area}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return '<script type="application/ld+json">' + json.dumps(biz, ensure_ascii=False) + '</script>\n<script type="application/ld+json">' + json.dumps(fq, ensure_ascii=False) + '</script>'

APPBR = {a[0]: set(a[4]) for a in APPS}
AMAP = {a[0]: a for a in APPS}
def brand_apps(b): return [a for a in APPS if b in APPBR[a[0]]]

def others_foot(cur_brand=None):
    return "".join(f'<a href="{BASE}/{a[0]}/">صيانة {a[1]}</a>' for a in APPS)

def nav_for(brand=None):
    n = [("الرئيسية", BASE + "/")] + [(a[1], f"{BASE}/{a[0]}/") for a in APPS]
    n.append(("غسالات الأطباق", f"{BASE}/dishwashers/"))
    return n

OTHER_APPS = [
 ("❄️", "تكييفات", "شحن الفريون والتنظيف وإصلاح الكمبروسر والمروحة وأعطال البوردة."),
 ("🍽️", "غسالات أطباق", "مشاكل التصريف والتسخين والرش وعدم بدء الدورة."),
 ("🌀", "نشافات ملابس", "التسخين والدوران وفلتر الهواء وأعطال الحساسات."),
 ("🍲", "ميكروويف وشفاطات", "إصلاح الميكروويف والشفاطات وأجهزة المطبخ."),
 ("🚿", "سخانات", "الريزستانس والترموستات ومنع النقط."),
 ("🧊", "ديب فريزر", "عدم التجميد وتكوّن الثلج والكمبروسر."),
]

def steps_box():
    s = [("١", "اتصل بنا", "اذكر نوع الجهاز والماركة والعطل."), ("٢", "تحديد الموعد", "نحدد معك موعد زيارة الفني في منطقتك."), ("٣", "الفحص والإصلاح", "الفني يفحص الجهاز ويحدد العطل ثم يبدأ الإصلاح.")]
    return box("كيف نخدمك", cards([(f"{n}. {t}", d, None) for n, t, d in s]))

def brand_home(b):
    br = BMAP[b]; ar = br[1]; col = (br[3], br[4])
    url = f"{BASE}/{b}/"
    title = f"صيانة {ar} في مصر {PHONE} | {SLOGAN}"
    h1 = f"صيانة {ar} في مصر"
    desc = f"صيانة أجهزة {ar} ({br[2]}) المنزلية في كل المحافظات. اتصل {PHONE}."
    apps = brand_apps(b)
    items, fq = faq(br, "محافظتك")
    app_cards = [(f"صيانة {a[1]} {ar}", a[5], f"{BASE}/{a[0]}/{b}.html") for a in apps] + [(f"صيانة {t} {ar}", d, None) for _, t, d in OTHER_APPS]
    govs = chips([(g[1], f"{BASE}/{b}/{g[0]}.html") for g in GOVS])
    body = (f'<div class="sum"><b>باختصار:</b> فنيون لفحص وإصلاح أجهزة {ar} المنزلية في 27 محافظة. اختر الجهاز أو المحافظة للوصول إلى الصفحة المناسبة.</div>'
            + box(f"أجهزة {ar} التي نصلحها", cards(app_cards))
            + box(f"اختر محافظتك", govs)
            + steps_box() + fq
            + box("ماركات أخرى", chips([(x[1], f"{BASE}/{x[0]}/") for x in BRANDS if x[0] != b])))
    return f"{b}/index.html", url, page(title, desc, url, col, nav_for(), f"صيانة {ar} في مصر", h1, f"فحص وإصلاح أجهزة {ar} في منزلك. اختر الجهاز أو محافظتك.", "🛠️", f"صيانة {ar}", body, ld(br, h1, url, "مصر", items), others_foot())

def brand_gov(b, gi):
    br = BMAP[b]; ar = br[1]; col = (br[3], br[4]); g = GOVS[gi]
    gs, gn, areas = g
    url = f"{BASE}/{b}/{gs}.html"
    title = f"صيانة {ar} في {gn} {PHONE} | {SLOGAN}"
    h1 = f"صيانة {ar} في {gn}"
    desc = f"صيانة أجهزة {ar} في {gn}: ثلاجات وغسالات وبوتاجازات وتكييفات. نخدم {'، '.join(areas[:4])}. اتصل {PHONE}."
    apps = brand_apps(b)
    items, fq = faq(br, gn)
    app_cards = [(f"صيانة {a[1]} {ar} في {gn}", a[5], (f"{BASE}/{a[0]}/{b}/{gs}.html" if a[0] not in NOGOV else f"{BASE}/{a[0]}/{b}.html")) for a in apps] + [(f"{t}", d, None) for _, t, d in OTHER_APPS]
    near = [GOVS[(gi + k) % len(GOVS)] for k in range(1, 9)]
    body = (f'<div class="sum"><b>باختصار:</b> نوفر فنياً لفحص وإصلاح أجهزة {ar} في {gn} ومناطقها، اتصل واذكر منطقتك والعطل.</div>'
            + box(f"مناطق الخدمة في {gn}", '<div class="chips">' + "".join(f"<span>{esc(a)}</span>" for a in areas) + f'<span>وباقي مناطق {esc(gn)}</span></div>')
            + box(f"أجهزة {ar} التي نصلحها في {gn}", cards(app_cards))
            + steps_box() + fq
            + box(f"صيانة {ar} في محافظات أخرى", chips([(f"{n[1]}", f"{BASE}/{b}/{n[0]}.html") for n in near]))
            + box(f"روابط", f'<div class="crumb"><a href="{BASE}/{b}/">كل خدمات صيانة {ar}</a></div>' ))
    return f"{b}/{gs}.html", url, page(title, desc, url, col, nav_for(), f"صيانة {ar} في {gn}", h1, f"هل جهاز {ar} لديك في {gn} متعطل؟ اتصل بنا واذكر منطقتك لنحدد موعد الزيارة.", "📍", gn, body, ld(br, h1, url, gn, items), others_foot())

def _dist_box(slug):
    if slug not in areas.SLUGS:
        return '<div class="chips">' + "".join(f"<span>{esc(g[1])}</span>" for g in GOVS) + "</div>"
    allowed = areas.SLUG_GOVS.get(slug)
    gs = [g for g in (list(GOVS) + areas.EXTRA) if allowed is None or g[0] in allowed]
    return chips([(g[1], f"{BASE}/{slug}/cities/{g[0]}.html") for g in gs])

def hub(a):
    slug, ar, one, icon, brands, txt, faults = a
    url = f"{BASE}/{slug}/"
    title = f"صيانة {ar} عموماً"
    desc = f"صيانة {ar} لجميع الماركات في كل محافظات مصر. اختر الماركة أو اتصل {PHONE}."
    body = (f'<div class="sum"><b>باختصار:</b> {esc(txt)}</div>'
            + box(f"ماركات {ar} التي نصلحها", cards([(f"صيانة {ar} {BMAP[x][1]}", BMAP[x][2], f"{BASE}/{slug}/{x}.html") for x in brands]))
            + box(f"أشهر أعطال {ar}", cards([(t, d, None) for t, d in faults]))
            + box(f"مناطق الخدمة", _dist_box(slug))
            + steps_box()
            + box("أجهزة أخرى", chips([(f"صيانة {o[1]}", f"{BASE}/{o[0]}/") for o in APPS if o[0] != slug])))
    items = [(f"هل تصلحون {ar} لجميع الماركات؟", f"نصلح {ar} لمعظم الماركات المتداولة في مصر. اتصل على {PHONE} واذكر الماركة."),
             ("كيف أحجز زيارة الفني؟", f"اتصل على {PHONE} واذكر نوع الجهاز والماركة والعطل ومنطقتك.")]
    body += box("أسئلة شائعة", "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a_)}</p></details>" for q, a_ in items))
    return f"{slug}/index.html", url, page(title, desc, url, HUBC, nav_for(), f"صيانة {ar} في كل مصر", title, txt, icon, f"صيانة {ar}", body, ld(None, title, url, "مصر", items), others_foot())

def _has_content(tree, b, gov):
    return ("%s/%s/%s.html" % (tree, b, gov)) in _content_keys(tree)


def app_brand(a, b):
    slug, ar, one, icon, brands, txt, faults = a
    br = BMAP[b]; bn = br[1]; col = (br[3], br[4])
    url = f"{BASE}/{slug}/{b}.html"
    title = f"صيانة {ar} {bn} في مصر {PHONE} | {SLOGAN}"
    h1 = f"صيانة {ar} {bn} في مصر"
    desc = f"صيانة {ar} {bn} ({br[2]}) في كل المحافظات. اختر محافظتك أو اتصل {PHONE}."
    items, fq = faq(br, "محافظتك", ar)
    sib = [x for x in brands if x != b]; j = brands.index(b)
    near = [sib[(j + k) % len(sib)] for k in range(min(8, len(sib)))]
    body = (f'<div class="sum"><b>باختصار:</b> {esc(txt)} متخصصون في {one} {bn} في 27 محافظة.</div>'
            + box(f"أشهر أعطال {ar} {bn}", cards([(t, d, None) for t, d in faults]))
            + box(f"اختر محافظتك", chips([(g[1], (f"{BASE}/{slug}/{b}/{g[0]}.html" if slug not in NOGOV else f"{BASE}/{b}/{g[0]}.html")) for g in (GOVS if b not in CONTENT_GATED else [x for x in GOVS if _has_content(slug, b, x[0])])]))
            + fq
            + box(f"ماركات أخرى من {ar}", chips([(BMAP[x][1], f"{BASE}/{slug}/{x}.html") for x in near]))
            + box("روابط", f'<div class="chips"><a href="{BASE}/{slug}/">كل ماركات {ar}</a><a href="{BASE}/{b}/">كل خدمات صيانة {bn}</a></div>'))
    return f"{slug}/{b}.html", url, page(title, desc, url, col, nav_for(), f"صيانة {ar} {bn}", h1, f"فني متخصص لفحص وإصلاح {one} {bn} في منزلك. اختر محافظتك أو اتصل بنا.", icon, f"{ar} {bn}", body, ld(br, h1, url, "مصر", items), others_foot())

def app_brand_gov(a, b, gi):
    slug, ar, one, icon, brands, txt, faults = a
    br = BMAP[b]; bn = br[1]; col = (br[3], br[4]); g = GOVS[gi]
    gs, gn, areas = g
    url = f"{BASE}/{slug}/{b}/{gs}.html"
    title = f"صيانة {ar} {bn} في {gn} {PHONE} | {SLOGAN}"
    h1 = f"صيانة {ar} {bn} في {gn}"
    desc = f"صيانة {ar} {bn} في {gn}: نخدم {'، '.join(areas[:4])} وباقي المناطق. اتصل {PHONE}."
    items, fq = faq(br, gn, ar)
    near_g = [GOVS[(gi + k) % len(GOVS)] for k in range(1, 9)]
    sib = [x for x in brands if x != b]; j = brands.index(b)
    near_b = [sib[(j + k) % len(sib)] for k in range(min(8, len(sib)))]
    body = (f'<div class="sum"><b>باختصار:</b> نوفر فنياً لفحص وإصلاح {one} {bn} في {gn}. {esc(txt)}</div>'
            + box(f"مناطق الخدمة في {gn}", '<div class="chips">' + "".join(f"<span>{esc(x)}</span>" for x in areas) + f"<span>وباقي مناطق {esc(gn)}</span></div>")
            + box(f"أشهر أعطال {ar} {bn} في {gn}", cards([(t, d, None) for t, d in faults]))
            + steps_box() + fq
            + box(f"صيانة {ar} {bn} في محافظات أخرى", chips([(n[1], f"{BASE}/{slug}/{b}/{n[0]}.html") for n in near_g]))
            + box(f"صيانة {ar} في {gn} لماركات أخرى", chips([(BMAP[x][1], f"{BASE}/{slug}/{x}/{gs}.html") for x in near_b]))
            + box("روابط", f'<div class="chips"><a href="{BASE}/{slug}/">كل ماركات {ar}</a><a href="{BASE}/{slug}/{b}.html">{ar} {bn} في كل المحافظات</a><a href="{BASE}/{b}/{gs}.html">كل أجهزة {bn} في {gn}</a></div>'))
    return f"{slug}/{b}/{gs}.html", url, page(title, desc, url, col, nav_for(), f"{ar} {bn} · {gn}", h1, f"هل {one} {bn} لديك في {gn} متعطلة؟ اتصل بنا واذكر منطقتك والعطل لنحدد موعد الزيارة.", icon, f"{ar} {bn} في {gn}", body, ld(br, h1, url, gn, items), others_foot())

# META_OVERRIDE: per-path title/description/h1 overrides from _content/meta.json
META_OVERRIDE = {}
_mo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_content", "meta.json")
if os.path.isfile(_mo):
    with open(_mo, encoding="utf-8") as _f:
        META_OVERRIDE = json.load(_f)



# --- flat/nested pairing -------------------------------------------------
# A flat /<brand>/<gov>.html is a thin clone of the nested appliance page. When a
# written piece exists for the nested page, the flat twin is pointed at it and
# deindexed here, so a batch cannot forget the pairing.
NEST_TREES = ("fridges", "washing-machines", "cookers", "ac")
_ckey_cache = {}


def _content_keys(tree):
    if tree not in _ckey_cache:
        jp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_content", tree + ".json")
        ks = set()
        if os.path.isfile(jp):
            with open(jp, encoding="utf-8") as f:
                ks = set(json.load(f).keys())
        _ckey_cache[tree] = ks
    return _ckey_cache[tree]


def nested_for(p):
    """p is <brand>/<gov>.html; return the nested path if a written piece exists for it."""
    seg = p[:-5].split("/")
    if len(seg) != 2:
        return None
    b, gov = seg
    for t in NEST_TREES:
        k = "%s/%s/%s.html" % (t, b, gov)
        if k in _content_keys(t):
            return k
    return None

def apply_meta(h, p):
    m = META_OVERRIDE.get(p)
    if not m:
        return h
    if m.get("title"):
        h = re.sub(r"<title>.*?</title>", lambda _x: "<title>" + esc(m["title"]) + "</title>", h, count=1, flags=re.S)
    if m.get("desc"):
        h = re.sub(r'<meta name="description" content="[^"]*">', lambda _x: '<meta name="description" content="' + esc(m["desc"]) + '">', h, count=1)
    if m.get("h1"):
        h = re.sub(r"<h1>.*?</h1>", lambda _x: "<h1>" + esc(m["h1"]) + "</h1>", h, count=1, flags=re.S)
    if m.get("canonical"):
        h = re.sub(r'<link rel="canonical" href="[^"]*">', lambda _x: '<link rel="canonical" href="' + esc(m["canonical"]) + '">', h, count=1)
    if m.get("noindex") and '<meta name="robots"' not in h:
        h = h.replace("</head>", '<meta name="robots" content="noindex, follow">\n</head>', 1)
    return h


BODY_OPEN = '<main id="more"><div class="wrap">\n'
BODY_CLOSE = '\n<div class="cl">'


def apply_body(h, body):
    i = h.find(BODY_OPEN)
    j = h.find(BODY_CLOSE)
    if i < 0 or j <= i:
        return h
    return h[:i + len(BODY_OPEN)] + body.strip() + h[j:]


def write(path, s):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


AREA_NAMES = {g[0]: g[1] for g in GOVS}
AREA_NAMES.update({e[0]: e[1] for e in areas.EXTRA})
AREA_NAMES.update({"banha": "بنها", "tanta": "طنطا", "mansoura": "المنصورة",
                   "mahalla": "المحلة الكبرى", "kafr-dawar": "كفر الدوار", "kafr-zayat": "كفر الزيات"})
APP_NAMES = {a[0]: a[1] for a in APPS}
APP_NAMES.setdefault("dishwashers", "غسالات الأطباق")


def content_page(p):
    """Shell for a page that exists only because _content holds a fragment for it."""
    seg = p[:-5].split("/")
    if len(seg) == 2:
        b, place = seg
        app = None
    else:
        slug, b, place = seg[0], seg[1], seg[2]
        app = APP_NAMES.get(slug, slug)
    br = BMAP[b]; ar = br[1]; col = (br[3], br[4])
    pn = AREA_NAMES.get(place, place)
    url = f"{BASE}/{p}"
    if app:
        h1 = f"صيانة {app} {ar} في {pn}"
        desc = f"صيانة {app} {ar} في {pn}: فحص وتحديد العطل قبل أي تغيير قطعة. اتصل {PHONE}."
    else:
        h1 = f"صيانة {ar} في {pn}"
        desc = f"صيانة أجهزة {ar} في {pn}: فحص وتحديد العطل قبل تغيير أي قطعة. اتصل {PHONE}."
    title = f"{h1} {PHONE} | {SLOGAN}"
    items = faq(br, pn, app)[0]
    body = f'<div class="sum"><b>باختصار:</b> فحص وإصلاح في {pn}، وتحديد العطل قبل أي تغيير قطعة. اتصل {PHONE}.</div>'
    return p, url, page(title, desc, url, col, nav_for(), h1, h1,
                        f"هل جهازك في {pn} متعطل؟ اتصل واذكر العطل لنحدد موعد الزيارة.",
                        "📍", pn, body, ld(br, h1, url, pn, items), others_foot())


def section_hub(slug, name, keys, icon="🍽️"):
    url = f"{BASE}/{slug}/"
    title = f"صيانة {name} في مصر {PHONE} | {SLOGAN}"
    desc = f"صيانة {name} داخل المنزل: فحص وتحديد العطل قبل تغيير أي قطعة. اختر منطقتك. اتصل {PHONE}."
    items = []
    for k in sorted(keys):
        parts = k[:-5].split("/")
        place = parts[-1]
        pn = AREA_NAMES.get(place, place)
        items.append((pn, f"{BASE}/{k}"))
    body = (box("مناطق الخدمة", chips(items))
            + box("إيه اللي بنشتغل عليه", "<p>مشاكل التصريف والتسخين والرش وعدم بدء الدورة، مع تحديد السبب قبل تغيير أي قطعة.</p>")
            + box("إزاي بنشتغل", f"<p>اتصل على {PHONE} واذكر المنطقة والعطل، ونحدد معاد الزيارة.</p>"))
    return f"{slug}/index.html", url, page(title, desc, url, ("#0b5394", "#06315a"), nav_for(), name,
                                          f"صيانة {name} في كل مصر",
                                          "هل جهازك متعطل؟ اتصل واذكر العطل والمنطقة.",
                                          icon, name, body)


def main():
    urls = [BASE + "/"]
    n = 0
    emitted = set()
    here = os.path.dirname(os.path.abspath(__file__))
    cache = {}

    def override(p):
        if "/cities/" in p:
            dp = os.path.join(here, "..", "_content", "districts.json")
            if os.path.isfile(dp):
                if "__districts__" not in cache:
                    with open(dp, encoding="utf-8") as f:
                        cache["__districts__"] = json.load(f)
                db = cache["__districts__"].get(p)
                if db is not None:
                    return db
        brand = p.split("/")[0]
        if brand not in cache:
            jp = os.path.join(here, "..", "_content", brand + ".json")
            if os.path.isfile(jp):
                with open(jp, encoding="utf-8") as f:
                    cache[brand] = json.load(f)
            else:
                cache[brand] = {}
        body = cache[brand].get(p)
        if body is None:
            fp = os.path.join(here, "..", "_content", p)
            if os.path.isfile(fp):
                with open(fp, encoding="utf-8") as f:
                    body = f.read()
        return body

    def emit(t):
        nonlocal n
        p, u, h = t
        emitted.add(p)
        body = override(p)
        if body:
            h = apply_body(h, body)
        h = apply_meta(h, p)
        np_ = nested_for(p)
        if np_:
            nu = f"{BASE}/{np_}"
            h = re.sub(r'<link rel="canonical" href="[^"]*">', lambda _x: '<link rel="canonical" href="' + nu + '">', h, count=1)
            if '<meta name="robots"' not in h:
                h = h.replace("</head>", '<meta name="robots" content="noindex, follow">\n</head>', 1)
            u = None
        write(p, h)
        if u:
            urls.append(u)
        n += 1
    for b in BRANDS:
        emit(brand_home(b[0]))
        for gi in range(len(GOVS)):
            emit(brand_gov(b[0], gi))
    for a in APPS:
        for x in a[4]:
            assert x in BMAP, x
        emit(hub(a))
        for b in a[4]:
            emit(app_brand(a, b))
            for gi in (range(len(GOVS)) if a[0] not in NOGOV else []):
                if b in CONTENT_GATED and not _has_content(a[0], b, GOVS[gi][0]):
                    continue
                emit(app_brand_gov(a, b, gi))
    for t in areas.pages(globals()):
        emit(t)
    for t in water_coolers.pages():
        emit(t)
    for t in heaters.pages(globals()):
        emit(t)
    cdir = os.path.join(here, "..", "_content")
    if os.path.isdir(cdir):
        for fn in sorted(os.listdir(cdir)):
            if not fn.endswith(".json"):
                continue
            with open(os.path.join(cdir, fn), encoding="utf-8") as f:
                keys = list(json.load(f).keys())
            for p in sorted(keys):
                if p in emitted:
                    continue
                segs = p[:-5].split("/")
                bslug = segs[0] if len(segs) == 2 else (segs[1] if len(segs) > 2 else "")
                if bslug not in BMAP:
                    print("skip (unknown brand):", p)
                    continue
                emit(content_page(p))
    dj = os.path.join(cdir, "dishwashers.json")
    if os.path.isfile(dj):
        with open(dj, encoding="utf-8") as f:
            dkeys = list(json.load(f).keys())
        emit(section_hub("dishwashers", "غسالات الأطباق", dkeys))

    _ex = set()
    _exp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_content", "sitemap-exclude.json")
    if os.path.isfile(_exp):
        with open(_exp, encoding="utf-8") as _f:
            _ex = set(json.load(_f))
    urls = [u for u in urls if u not in _ex]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    print(n, "pages,", len(urls), "urls")

main()
