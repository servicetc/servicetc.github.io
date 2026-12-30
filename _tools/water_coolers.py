#!/usr/bin/env python3
# Water-cooler section generator: home + 3 governorates + areas + brand pages.
# Self-contained; 1-build.py imports pages() and merges the URLs into sitemap.xml.
import html, json

BASE = "https://servicetc.github.io"
PHONE = "01105078925"
ROOT = "water-coolers"

# slug, arabic, english, color, dark, intro, fault note
BRANDS = [
    ("koldair", "كولدير", "Koldair", "#8b0000", "#4d0000",
     "كولدير من أقدم وأشهر ماركات مبردات المياه في مصر، وموديلاتها زي Classic وSlim منتشرة في البيوت والمكاتب والمحلات. أغلب موديلاتها بتلات حنفيات وبتبريد قوي يناسب الجو المصري، وأغلب أعطالها بتتصلح في مكانها.",
     "أكثر ما يصلنا في مبردات كولدير: ضعف التبريد مع الاستخدام الطويل، ومية بتنقط من الحنفيات، وتوقف المياه السخنة."),
    ("tornado", "تورنيدو", "Tornado", "#d64500", "#7a2800",
     "تورنيدو من أوسع ماركات المبردات انتشاراً في مصر، وليها موديلات تحميل علوي وتحميل سفلي زي WDM-H40ADE بتلات حنفيات، وموديلات فيها ثلاجة صغيرة تحت المبرد.",
     "أكثر ما يصلنا في مبردات تورنيدو: أعطال المياه السخنة والسخان، ومية بتنقط من وصلة القارورة في موديلات التحميل العلوي."),
    ("fresh", "فريش", "Fresh", "#0a7cc2", "#064a73",
     "فريش ماركة مصرية معروفة ومبرداتها منتشرة في كل مكان، بموديلات تحميل علوي وسفلي بحنفيتين أو تلاتة، وأغلب أعطالها بتتصلح في مكانها.",
     "أكثر ما يصلنا في مبردات فريش: ضعف التبريد بسبب الترموستات، وانسداد الحنفيات، ومية بتنقط من الخزان بعد فترة استخدام."),
    ("bergen", "بيرجن", "Bergen", "#0d6b6b", "#063d3d",
     "بيرجن متخصصة في مبردات المياه وبتستخدم خزانات ستانلس ستيل مقاومة للصدأ، وبعض موديلاتها فيها فلتر مياه وشاشة ديجيتال وتحميل سفلي، وده بيخليها من الفئة الأعلى في السوق.",
     "أكثر ما يصلنا في مبردات بيرجن: أعطال الفلاتر ومضخة التحميل السفلي، وضعف التبريد في الموديلات القديمة."),
    ("whitepoint", "وايت بوينت", "White Point", "#5b3fd1", "#32218a",
     "وايت بوينت عندها موديلات تحميل علوي وسفلي، وبعضها بكابينة تبريد سفلية، وتصميماتها حديثة ومناسبة للبيوت والمكاتب.",
     "أكثر ما يصلنا في مبردات وايت بوينت: مشاكل السخان والمياه السخنة، وضعف التبريد، وأعطال اللمبات والمؤشرات."),
    ("jac", "جاك", "Jac", "#b86e00", "#6b3f00",
     "جاك من الماركات الاقتصادية المنتشرة، موديلاتها بسيطة بحنفيتين بارد وساخن وبتصلح للاستخدام الخفيف في البيت أو المحل الصغير.",
     "أكثر ما يصلنا في مبردات جاك: توقف التسخين، ومية بتنقط من الحنفيات، وضعف التبريد في فصل الصيف."),
    ("akai", "أكاي", "Akai", "#a50034", "#5c001d",
     "أكاي من الفئة الاقتصادية في السوق المصري، بتصميمات بسيطة بارد/ساخن، ومنتشرة في المحلات والمكاتب الصغيرة.",
     "أكثر ما يصلنا في مبردات أكاي: أعطال السخان، ومية بتنقط من الخزان، وضعف التبريد مع الاستخدام."),
    ("nikai", "نيكاي", "Nikai", "#0b6e4f", "#063f2e",
     "نيكاي منتشرة في مصر بموديلات اقتصادية ومتوسطة، بعضها بتلات حنفيات وبكابينة حفظ سفلية.",
     "أكثر ما يصلنا في مبردات نيكاي: مية بتنقط من الحنفيات، وتوقف المياه السخنة، وأصوات من الكمبروسر."),
    ("midea", "ميديا", "Midea", "#1b6ec2", "#0e3f70",
     "ميديا عندها موديلات مبردات بتصميمات حديثة، منها تحميل سفلي وشاشات تحكم، وكفاءتها في الكهرباء كويسة.",
     "أكثر ما يصلنا في مبردات ميديا: أعطال مضخة التحميل السفلي، ومشاكل الشاشة والتحكم، وضعف التبريد."),
    ("hisense", "هايسنس", "Hisense", "#0b7a3f", "#064524",
     "هايسنس دخلت سوق مبردات المياه بموديلات حديثة موفرة في الكهرباء، وتصميماتها عملية للبيت والمكتب.",
     "أكثر ما يصلنا في مبردات هايسنس: أعطال الترموستات والسخان، وتنظيف الخزان من الرواسب."),
    ("beko", "بيكو", "Beko", "#0b5394", "#06315a",
     "بيكو ماركة معروفة في الأجهزة المنزلية، ومبرداتها بتصميم أنيق وخامات كويسة، ومنتشرة في المحلات الكبيرة.",
     "أكثر ما يصلنا في مبردات بيكو: ضعف التبريد، وأعطال الحنفيات، ومية بتنقط شوية من الوصلات."),
    ("touch", "تاتش", "Touch", "#7b1fa2", "#45115c",
     "تاتش من الماركات الحديثة في السوق، موديلاتها فيها شاشات وتحكم باللمس وتصميمات مختلفة عن التقليدي.",
     "أكثر ما يصلنا في مبردات تاتش: أعطال شاشة التحكم والحساسات، ومشاكل السخان والتبريد."),
    ("purity", "بيورتي", "Purity", "#0097a7", "#00565f",
     "بيورتي ماركة مبردات مياه بتركيز على الفلاتر ومعالجة المياه، وموديلاتها منتشرة في المساجد والمكاتب والمحلات اللي بيشرب منها ناس كتير.",
     "أكثر ما يصلنا في مبردات بيورتي: انسداد الفلتر وضعف التدفق، وترسبات في الخزان، وضعف التبريد مع الاستخدام المتواصل."),
    ("grand", "جراند", "Grand", "#c2410c", "#6b2407",
     "جراند ماركة منتشرة في السوق المصري وليها موديلات مبردات مياه بتصميمات عملية.",
     "أكثر ما يصلنا في مبردات جراند: مية بتنقط من الحنفيات، وضعف التبريد، وأعطال المياه السخنة."),
]


# governorates added for the brand-article batch: emit only what has a written piece
# (no empty template pages). Pieces live in _content/water-coolers.json.
import os
_PIECES = set()
_pj = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_content", "water-coolers.json")
if os.path.isfile(_pj):
    with open(_pj, encoding="utf-8") as _f:
        for _k in json.load(_f):
            _s = _k[:-5].split("/")
            if len(_s) == 3 and _s[0] == ROOT:
                _PIECES.add((_s[1], _s[2]))
PIECES_ONLY = {"assiut", "beni-suef", "fayoum"}

# slug, name, [(area slug, area name)], article paragraphs
GOVS = [
    ("cairo", "القاهرة",
     [("nasr-city", "مدينة نصر"), ("heliopolis", "مصر الجديدة"), ("maadi", "المعادي"),
      ("mokattam", "المقطم"), ("helwan", "حلوان"), ("shubra", "شبرا"),
      ("ain-shams", "عين شمس"), ("zeitoun", "الزيتون"), ("marg", "المرج"),
      ("downtown", "وسط البلد"), ("new-cairo", "القاهرة الجديدة"), ("zamalek", "الزمالك")],
     ["مبرد المياه في القاهرة شغال تقريباً طول السنة، في البيت والمكتب والمحل والجيم، ومع شغل الصيف والمواسير القديمة في بعض المناطق بتظهر أعطال متكررة: تبريد ضعيف، ومية بتنقط، ومياه سخنة واقفة. فنيينا بيغطوا كل أحياء القاهرة من مدينة نصر لحلوان، وبيوصلوا لحد باب البيت.",
      "الزيارة بتبدأ بفحص كامل: دائرة الكهرباء، السخان، الترموستات، الكمبروسر، الخزان والحنفيات. بنحدد العطل الأول ونقولك إيه المشكلة قبل ما نغير أي قطعة، ولو المشكلة رائحة أو طعم في المياه بنعمل تنظيف وتعقيم كامل للخزان والمواسير."]),
    ("giza", "الجيزة",
     [("mohandessin", "المهندسين"), ("dokki", "الدقي"), ("agouza", "العجوزة"),
      ("imbaba", "إمبابة"), ("faisal", "فيصل"), ("haram", "الهرم"),
      ("boulaq", "بولاق الدكرور"), ("omraniya", "العمرانية"), ("talbia", "الطالبية"),
      ("hadayek-ahram", "حدائق الأهرام"), ("october", "6 أكتوبر"), ("sheikh-zayed", "الشيخ زايد")],
     ["من المهندسين والدقي لحد 6 أكتوبر والشيخ زايد، مبردات المياه في الجيزة شغالة في البيوت والشركات والعيادات. المياه في بعض مناطق الجيزة فيها نسبة رواسب أعلى، وده بيسد الحنفيات وبيجيب رائحة للخزان أسرع من المعتاد، فالتنظيف الدوري مهم.",
      "الفني بيوصل لمنطقتك في الجيزة وبيعمل فحص كامل للمبرد: الكهرباء، السخان، الترموستات، الكمبروسر، والحنفيات. بنفك وننظف الخزان ونعقمه لو فيه رائحة أو ترسبات، ونحدد العطل ونتفق على الإصلاح قبل التنفيذ."]),
    ("alexandria", "الإسكندرية",
     [("smouha", "سموحة"), ("raml-station", "محطة الرمل"), ("sidi-gaber", "سيدي جابر"),
      ("montaza", "المنتزه"), ("miami", "ميامي"), ("agami", "العجمي"),
      ("sporting", "سبورتنج"), ("gleem", "جليم"), ("fleming", "فلمنج"),
      ("ibrahimia", "الابراهيمية"), ("moharam-bek", "محرم بك"), ("abu-qir", "أبو قير")],
     ["الرطوبة في الإسكندرية بتأثر على الأجهزة الكهربائية، ومبردات المياه فيها بتعاني من الصدأ في الوصلات وضعف الكهرباء في بعض المناطق، بالإضافة للأعطال المعتادة: تبريد ضعيف، ومية بتنقط، وسخان واقف. فنيينا بيغطوا الإسكندرية من أبو قير لحد العجمي.",
      "في الزيارة بنفحص المبرد بالكامل: الكهرباء والفيوز الحراري، السخان والترموستات، الكمبروسر ودائرة التبريد، والخزان والحنفيات. بنركز على الوصلات المعرضة للصدأ بسبب رطوبة الجو، وننظف ونعقم الخزان لو المياه طعمها اتغير."]),
    ("north-coast", "الساحل الشمالي",
     [("marina", "مارينا"), ("marassi", "مراسي"), ("hacienda", "هاسيندا"),
      ("sidi-abdelrahman", "سيدي عبد الرحمن"), ("ras-el-hekma", "رأس الحكمة"),
      ("alamein", "العلمين"), ("dabaa", "الضبعة"), ("fouka", "فوكة")],
     ["مبردات المياه في الساحل الشمالي بتشتغل بكثافة في الصيف في الشاليهات والفلل والمارينا، وبتقف شهور طويلة في الشتا. الوقفة الطويلة مع رطوبة الجو وملوحة الهواء بتسبب مشاكل معروفة: صدأ في الوصلات، ترسبات ورائحة في الخزان، وأعطال في الكمبروسر أول ما يشتغل بعد الشتا.",
      "الفني بيوصل لقريتك أو كومباوندك في الساحل من مارينا لحد الضبعة، وبيعمل فحص كامل قبل بداية الموسم أو وقت العطل: الكهرباء والسخان والترموستات والكمبروسر والحنفيات، مع تنظيف وتعقيم الخزان والمواسير بعد فترات الوقفة، وتحديد العطل قبل تغيير أي قطعة."]),
    ("sokhna", "العين السخنة",
     [("porto", "بورتو السخنة"), ("galala", "الجلالة"), ("mont-galala", "المونت جلالة"),
      ("stella", "ستيلا دي ماري"), ("lasirena", "لاسيرينا"), ("cancun", "كانكون"),
      ("blumar", "بلومار")],
     ["العين السخنة مبقتش بس مصيف؛ مدينة الجلالة والقرى حواليها بقت سكن دائم لناس كتير، ومبردات المياه شغالة فيها طول السنة في الشاليهات والشقق والمكاتب. المياه الجوفية في المنطقة نسبة الأملاح فيها عالية، وده بيسرّع تراكم الرواسب في الخزان والحنفيات وبيأثر على طعم المياه.",
      "بنغطي السخنة من بورتو لحد بلومار: الفني بيفحص المبرد بالكامل، الكهرباء والسخان والترموستات والكمبروسر، وبينضف الخزان ويعقمه من الرواسب والأملاح، وبيحدد العطل ويتفق معك على الإصلاح قبل التنفيذ."]),
    ("hurghada", "الغردقة",
     [("dahar", "الدهار"), ("sakkala", "السقالة"), ("gouna", "الجونة"),
      ("sahl-hasheesh", "سهل حشيش"), ("makadi", "مكادي باي"), ("soma-bay", "سوما باي")],
     ["الغردقة جوها حار معظم السنة، فمبرد المياه فيها شغال باستمرار في البيوت والفنادق ومراكز الغطس والمكاتب. الحرارة العالية والتراب بيزودوا المجهود على الكمبروسر والمروحة، وأشهر الأعطال هناك: ضعف التبريد في عز الحر، مية بتنقط من الحنفيات، ورواسب الخزان.",
      "بنخدم الغردقة من الدهار والسقالة لحد الجونة وسوما باي. الزيارة بتشمل فحص دائرة التبريد والكمبروسر والسخان والترموستات والحنفيات، وتنظيف وتعقيم الخزان، وتحديد سبب العطل قبل أي إصلاح."]),
    ("assiut", "أسيوط", [],
     ["مبردات المياه في أسيوط بتشتغل في البيت والمسجد والمحل والمكتب، والاستخدام فيها بيتكثف في الصيف مع حرارة الجو ومية الشبكة اللي فيها أملاح. الأعطال اللي بتتكرر عندنا في المحافظة: ضعف التبريد، وترسبات في الخزان، ومية بتنقط من الحنفيات، والمياه السخنة بتقف.",
      "الفني بيوصل لحد باب البيت في أسيوط ومراكزها، وبيفحص المبرد بالكامل قبل أي إصلاح: الكهرباء والسخان والترموستات والكمبروسر والحنفيات والخزان. لو المبرد محتاج تنظيف وتعقيم للخزان والمواسير بنعمله في نفس الزيارة."]),
    ("fayoum", "الفيوم", [],
     ["مبردات المياه في الفيوم موجودة في البيوت والمكاتب والمحلات والمدارس، والاستخدام بيزيد في الصيف مع حرارة الجو ومية الشبكة اللي فيها أملاح. الأعطال اللي بتتكرر: ضعف التبريد، وترسبات في الخزان، ومية بتنقط من الحنفيات، والمياه السخنة بتقف.",
      "الفني بيغطي مدينة الفيوم ومراكزها، وبيفحص المبرد بالكامل قبل أي إصلاح: الكهرباء والسخان والترموستات والكمبروسر والحنفيات والخزان. لو المبرد محتاج تنظيف وتعقيم للخزان والمواسير بنعمله في نفس الزيارة."]),
    ("beni-suef", "بني سويف", [],
     ["مبردات المياه في بني سويف موجودة في البيوت والمكاتب والمحلات والمدارس، والاستخدام بيزيد في الصيف. الأعطال اللي بتتكرر: ضعف التبريد، وتوقف المياه السخنة، ومية بتنقط من الحنفيات أو من وصلة القارورة، وترسبات في الخزان مع مية الشبكة.",
      "الفني بيغطي بني سويف ومراكزها، وبيفحص الدائرة الكهربائية والسخان والترموستات والكمبروسر والحنفيات، ويحدد سبب العطل قبل أي إصلاح. المبرد اللي محتاج تنظيف وتعقيم للخزان بيتعمل في الزيارة نفسها."]),
]

FAULTS = [
    ("المياه مش بتبرد", "التبريد ضعيف أو معدوم. السبب غالباً في الكمبروسر أو الترموستات أو نقص غاز التبريد."),
    ("المياه السخنة مش بتسخن", "عطل في السخان (الهيتر) أو الترموستات أو حساس الحرارة، وأحياناً الفيوز الحراري."),
    ("مية بتنقط", "مياه بتنزل من الحنفية أو الخزان أو وصلة القارورة، وبتتحدد بالفحص."),
    ("طعم أو رائحة في المياه", "تراكم رواسب أو بكتيريا داخل الخزان والمواسير، وبيتحل بالتنظيف والتعقيم الكامل."),
    ("ضعف نزول المياه", "المياه نازلة بضعف من الحنفية بسبب انسداد في الحنفية أو مواسير التوزيع الداخلية."),
    ("صوت عالي أو اهتزاز", "طنين أو اهتزاز من الكمبروسر أو المروحة أثناء التشغيل."),
    ("المبرد مش شغال خالص", "الجهاز صامت تماماً. السبب مشكلة كهرباء أو فيوز أو بوردة تحكم."),
    ("لمبات المؤشر مطافية", "المبرد شغال لكن لمبات البارد/السخن مش بتنور بسبب اللمبة أو الوصلة."),
]

VISIT = [
    ("فحص كامل", "فحص دائرة الكهرباء ودائرة التبريد والسخان والترموستات قبل أي إصلاح."),
    ("تحديد العطل أولاً", "نحدد سبب العطل بالظبط ونتفق معك على الإصلاح قبل تغيير أي قطعة."),
    ("تنظيف وتعقيم", "تنظيف وتعقيم الخزان والحنفيات والمواسير الداخلية عند الحاجة."),
    ("اختبار بعد الإصلاح", "اختبار التبريد والتسخين والحنفيات قبل مغادرة الفني."),
]

CSS = """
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
.box p{color:var(--mu);margin-bottom:8px}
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
HUBC = ("#0284c7", "#0c4a6e")
ICON = "💧"

def esc(s): return html.escape(s, quote=True)

def tel():
    return f'<a class="pill" href="tel:{PHONE}">📞 {PHONE}</a>'

def page(title, desc, url, colors, tag, h1, lead, icon_t, body, ld="", foot_links=""):
    css = CSS % {"c": colors[0], "d": colors[1]}
    nav = "".join(f'<a href="{u}">{t}</a>' for t, u in
                  [("الرئيسية", BASE + "/"), ("مبردات المياه", f"{BASE}/{ROOT}/")] +
                  [(g[1], f"{BASE}/{ROOT}/{g[0]}/") for g in GOVS])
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
<div class="top"><div class="wrap in"><a class="nm" href="{BASE}/{ROOT}/">صيانة مبردات المياه</a><nav>{nav}</nav>{tel()}</div></div>
<div class="hero"><div class="wrap in">
<div class="art"><div class="big">{ICON}</div><div class="t">{esc(icon_t)}</div><div class="ph">📞 {PHONE}</div></div>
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
    return '<div class="chips">' + "".join(
        '<a%s href="%s">%s</a>' % (' class="cur"' if u == cur else "", u, esc(t))
        for t, u in items) + "</div>"

def cards(items):
    return '<div class="grid">' + "".join(
        (f'<a class="card" href="{u}"><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' if u
         else f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>')
        for t, d, u in items) + "</div>"

def paras(ps):
    return "".join(f"<p>{esc(p)}</p>" for p in ps)

def faq(place, brand_name=None):
    w = f"مبردات المياه {brand_name}" if brand_name else "مبردات المياه"
    items = [
     (f"هل تقومون بصيانة {w} في {place}؟",
      f"نعم، نستقبل طلبات صيانة {w} في {place}. اتصل على {PHONE} واذكر الماركة والعطل لنحدد موعد الزيارة."),
     (f"هل أنتم تابعون لشركة {brand_name}؟" if brand_name else "هل أنتم تابعون لماركة معينة؟",
      (f"لا، إحنا ورشة صيانة مستقلة ومبنمثلش الشركة." if brand_name
       else "لا، إحنا ورشة صيانة مستقلة لكل الماركات ومبنمثلش أي شركة.")),
     ("كيف أحجز زيارة الفني؟",
      f"اتصل على {PHONE} واذكر الماركة ووصف العطل وعنوانك، وسنحدد لك الموعد."),
     ("هل يتم الإصلاح داخل المنزل؟",
      "نعم، الفني يأتي إلى موقع المبرد ويفحصه ويحدد العطل أولاً، وأغلب الأعطال بتتصلح في مكانها."),
    ]
    html_ = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items)
    return items, box("أسئلة شائعة", html_)

def ld(name, url, area, items):
    biz = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
           "name": name, "url": url, "telephone": "+2" + PHONE, "areaServed": area}
    fq = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return ('<script type="application/ld+json">' + json.dumps(biz, ensure_ascii=False) + '</script>\n'
            '<script type="application/ld+json">' + json.dumps(fq, ensure_ascii=False) + '</script>')

def steps_box():
    s = [("١", "اتصل بنا", "اذكر ماركة المبرد والعطل ومنطقتك."),
         ("٢", "تحديد الموعد", "نحدد معك موعد زيارة الفني."),
         ("٣", "الفحص والإصلاح", "الفني يفحص المبرد ويحدد العطل ثم يبدأ الإصلاح.")]
    return box("كيف نخدمك", cards([(f"{n}. {t}", d, None) for n, t, d in s]))

def foot_links():
    return "".join(f'<a href="{BASE}/{ROOT}/{g[0]}/">صيانة مبردات المياه في {g[1]}</a>' for g in GOVS)

def home():
    url = f"{BASE}/{ROOT}/"
    title = "صيانة مبردات المياه"
    desc = f"صيانة مبردات المياه لكل الماركات في القاهرة والجيزة والإسكندرية. فحص وإصلاح داخل المنزل. اتصل {PHONE}."
    items, fq = faq("منطقتك")
    body = (f'<div class="sum"><b>باختصار:</b> فنيون لفحص وإصلاح مبردات المياه لكل الماركات في القاهرة والجيزة والإسكندرية. الزيارة داخل المنزل، والعطل يتحدد قبل أي إصلاح.</div>'
            + box("عن صيانة مبردات المياه", paras([
                "مبرد المياه جهاز شغال طول اليوم، ومع الاستخدام المستمر بتظهر أعطال متكررة: تبريد ضعيف، مياه سخنة واقفة، ومية بتنقط من الحنفيات، أو رائحة في المياه بسبب تراكم الرواسب في الخزان. أغلب هذه الأعطال بتتصلح في مكانها بعد فحص صحيح يحدد السبب الحقيقي بدل تغيير قطع على التخمين.",
                "نغطي القاهرة والجيزة والإسكندرية بفنيين متخصصين في مبردات المياه لكل الماركات المتداولة في مصر: كولدير، تورنيدو، فريش، بيرجن، وايت بوينت وغيرها. اختر محافظتك من تحت لتشوف المناطق والماركات التي نخدمها."]))
            + box("أشهر أعطال مبردات المياه", cards([(t, d, None) for t, d in FAULTS]))
            + box("اختر محافظتك", cards([(f"صيانة مبردات المياه في {g[1]}",
                  f"نخدم {'، '.join(a[1] for a in g[2][:4])} وباقي المناطق.",
                  f"{BASE}/{ROOT}/{g[0]}/") for g in GOVS]))
            + box("ماركات مبردات المياه التي نصلحها", cards([(b[1], b[2], None) for b in BRANDS]))
            + box("ماذا تشمل الزيارة", cards([(t, d, None) for t, d in VISIT]))
            + steps_box() + fq)
    return f"{ROOT}/index.html", url, page(title, desc, url, HUBC, "صيانة مبردات المياه",
        title, "فحص وإصلاح مبردات المياه لكل الماركات داخل المنزل. اختر محافظتك أو اتصل بنا مباشرة.",
        "صيانة مبردات المياه", body, ld(title, url, "القاهرة، الجيزة، الإسكندرية", items), foot_links())

def gov(gi):
    g = GOVS[gi]; gs, gn, areas, art = g
    url = f"{BASE}/{ROOT}/{gs}/"
    title = f"صيانة مبردات المياه في {gn}"
    desc = (f"صيانة مبردات المياه في {gn} لكل الماركات: نخدم {'، '.join(a[1] for a in areas[:4])} وباقي المناطق. اتصل {PHONE}." if areas
            else f"صيانة مبردات المياه في {gn} لكل الماركات: فحص وإصلاح داخل المنزل. اتصل {PHONE}.")
    items, fq = faq(gn)
    _bl = [b for b in BRANDS if (gs, b[0]) in _PIECES] if gs in PIECES_ONLY else BRANDS
    body = (f'<div class="sum"><b>باختصار:</b> نوفر فنياً لفحص وإصلاح مبردات المياه في {gn} وكل مناطقها. اتصل واذكر منطقتك والعطل.</div>'
            + box(f"صيانة مبردات المياه في {gn}", paras(art))
            + box("أشهر الأعطال التي نصلحها", cards([(t, d, None) for t, d in FAULTS]))
            + (box(f"مناطق الخدمة في {gn}", cards([(a[1], f"صيانة مبردات المياه في {a[1]}",
                  f"{BASE}/{ROOT}/{gs}/{a[0]}/") for a in areas])) if areas else "")
            + box(f"ماركات مبردات المياه في {gn}", cards([(f"صيانة {b[1]} في {gn}", b[2],
                  f"{BASE}/{ROOT}/{gs}/{b[0]}.html") for b in _bl]))
            + box("ماذا تشمل الزيارة", cards([(t, d, None) for t, d in VISIT]))
            + steps_box() + fq
            + box("محافظات أخرى", chips([(x[1], f"{BASE}/{ROOT}/{x[0]}/") for x in GOVS if x[0] != gs])))
    return f"{ROOT}/{gs}/index.html", url, page(title, desc, url, HUBC, f"صيانة مبردات المياه في {gn}",
        title, f"مبرد المياه عندك في {gn} متعطل؟ اتصل بنا واذكر منطقتك والعطل لنحدد موعد الزيارة.",
        gn, body, ld(title, url, gn, items), foot_links())

def area(gi, ai):
    g = GOVS[gi]; gs, gn, areas, art = g
    as_, an = areas[ai]
    url = f"{BASE}/{ROOT}/{gs}/{as_}/"
    title = f"صيانة مبردات المياه في {an}"
    desc = f"صيانة مبردات المياه في {an} ({gn}) لكل الماركات: فحص وإصلاح داخل المنزل. اتصل {PHONE}."
    items, fq = faq(an)
    body = (f'<div class="sum"><b>باختصار:</b> فني متخصص لفحص وإصلاح مبردات المياه في {an} وباقي مناطق {gn}. اختر الماركة أو اتصل بنا.</div>'
            + box(f"صيانة مبردات المياه في {an}", paras([
                f"لو مبرد المياه عندك في {an} بطل يبرد أو بيسرب أو المياه السخنة واقفة، الفني بيوصل لحد باب البيت. بنفحص المبرد بالكامل: الكهرباء والسخان والترموستات والكمبروسر والحنفيات، ونحدد العطل قبل أي إصلاح.",
                f"نخدم {an} والمناطق المجاورة لها في {gn}، وبنصلح كل ماركات مبردات المياه المتداولة. لو المشكلة رائحة أو ترسبات، بنعمل تنظيف وتعقيم كامل للخزان والمواسير."]))
            + box("أشهر أعطال مبردات المياه", cards([(t, d, None) for t, d in FAULTS]))
            + box(f"اختر ماركة المبرد في {an}", chips([(b[1], f"{BASE}/{ROOT}/{gs}/{as_}/{b[0]}.html") for b in BRANDS]))
            + steps_box() + fq
            + box(f"مناطق أخرى في {gn}", chips([(a[1], f"{BASE}/{ROOT}/{gs}/{a[0]}/") for a in areas if a[0] != as_]))
            + box("روابط", f'<div class="chips"><a href="{BASE}/{ROOT}/">صيانة مبردات المياه</a><a href="{BASE}/{ROOT}/{gs}/">كل مناطق {gn}</a></div>'))
    return f"{ROOT}/{gs}/{as_}/index.html", url, page(title, desc, url, HUBC, f"{an} · {gn}",
        title, f"مبرد المياه عندك في {an} متعطل؟ اتصل بنا واذكر الماركة والعطل لنحدد موعد الزيارة.",
        an, body, ld(title, url, an, items), foot_links())

def brand_gov(gi, b):
    g = GOVS[gi]; gs, gn, areas, art = g
    url = f"{BASE}/{ROOT}/{gs}/{b[0]}.html"
    title = f"صيانة {b[1]} مبردات المياه في {gn}"
    desc = (f"صيانة مبردات المياه {b[1]} ({b[2]}) في {gn}: فحص وإصلاح داخل المنزل في {'، '.join(a[1] for a in areas[:4])} وباقي المناطق. اتصل {PHONE}." if areas
            else f"صيانة مبردات المياه {b[1]} ({b[2]}) في {gn}: فحص وإصلاح داخل المنزل. اتصل {PHONE}.")
    items, fq = faq(gn, b[1])
    body = (f'<div class="sum"><b>باختصار:</b> فني متخصص في مبردات المياه {b[1]} في {gn} وكل مناطقها. العطل يتحدد بالفحص قبل أي إصلاح.</div>'
            + box(f"عن مبردات {b[1]}", paras([b[5], b[6],
                f"الزيارة بتشمل فحص الدائرة الكهربائية والسخان والترموستات والكمبروسر والخزان والحنفيات، وتحديد سبب العطل قبل تغيير أي قطعة. لو المبرد محتاج تنظيف وتعقيم للخزان بنعمله في نفس الزيارة."]))
            + box("أشهر الأعطال التي نصلحها", cards([(t, d, None) for t, d in FAULTS]))
            + (box(f"مناطق الخدمة في {gn}", chips([(a[1], f"{BASE}/{ROOT}/{gs}/{a[0]}/{b[0]}.html") for a in areas])) if areas else "")
            + box("ماذا تشمل الزيارة", cards([(t, d, None) for t, d in VISIT]))
            + steps_box() + fq
            + box(f"ماركات أخرى في {gn}", chips([(x[1], f"{BASE}/{ROOT}/{gs}/{x[0]}.html") for x in ([y for y in BRANDS if (gs, y[0]) in _PIECES] if gs in PIECES_ONLY else BRANDS) if x[0] != b[0]][:8]))
            + box("روابط", f'<div class="chips"><a href="{BASE}/{ROOT}/">صيانة مبردات المياه</a><a href="{BASE}/{ROOT}/{gs}/">كل مناطق {gn}</a>' + "".join(
                  f'<a href="{BASE}/{ROOT}/{x[0]}/{b[0]}.html">{b[1]} في {x[1]}</a>' for x in GOVS if x[0] != gs) + '</div>'))
    return f"{ROOT}/{gs}/{b[0]}.html", url, page(title, desc, url, (b[3], b[4]), f"{b[1]} · {gn}",
        title, f"مبرد {b[1]} عندك في {gn} متعطل؟ اتصل بنا واذكر منطقتك والعطل لنحدد موعد الزيارة.",
        f"مبردات {b[1]}", body, ld(title, url, gn, items), foot_links())

def brand_area(gi, ai, b):
    g = GOVS[gi]; gs, gn, areas, art = g
    as_, an = areas[ai]
    url = f"{BASE}/{ROOT}/{gs}/{as_}/{b[0]}.html"
    title = f"صيانة {b[1]} مبردات المياه في {an}"
    desc = f"صيانة مبردات المياه {b[1]} في {an} ({gn}): فحص وإصلاح داخل المنزل. اتصل {PHONE}."
    items, fq = faq(an, b[1])
    sib = [x for x in BRANDS if x[0] != b[0]]
    j = [i for i, x in enumerate(BRANDS) if x[0] == b[0]][0]
    near_b = [sib[(j + k) % len(sib)] for k in range(min(8, len(sib)))]
    near_a = [areas[(ai + k) % len(areas)] for k in range(1, min(9, len(areas)))]
    body = (f'<div class="sum"><b>باختصار:</b> نوفر فنياً لفحص وإصلاح مبردات المياه {b[1]} في {an} وباقي مناطق {gn}. اتصل واذكر العطل والموديل.</div>'
            + box(f"صيانة مبردات {b[1]} في {an}", paras([
                b[6],
                f"الفني بيوصل لمنطقتك في {an} وبيفحص المبرد بالكامل: الكهرباء والسخان والترموستات والكمبروسر والخزان والحنفيات، وبنحدد سبب العطل ونتفق على الإصلاح قبل التنفيذ."]))
            + box(f"أشهر أعطال مبردات {b[1]}", cards([(t, d, None) for t, d in FAULTS]))
            + steps_box() + fq
            + box(f"صيانة {b[1]} في مناطق أخرى من {gn}", chips([(a[1], f"{BASE}/{ROOT}/{gs}/{a[0]}/{b[0]}.html") for a in near_a]))
            + box(f"ماركات أخرى في {an}", chips([(x[1], f"{BASE}/{ROOT}/{gs}/{as_}/{x[0]}.html") for x in near_b]))
            + box("روابط", f'<div class="chips"><a href="{BASE}/{ROOT}/{gs}/{as_}/">كل الماركات في {an}</a><a href="{BASE}/{ROOT}/{gs}/{b[0]}.html">{b[1]} في كل {gn}</a><a href="{BASE}/{ROOT}/">صيانة مبردات المياه</a></div>'))
    return f"{ROOT}/{gs}/{as_}/{b[0]}.html", url, page(title, desc, url, (b[3], b[4]), f"{b[1]} · {an}",
        title, f"مبرد {b[1]} عندك في {an} متعطل؟ اتصل بنا واذكر العطل لنحدد موعد الزيارة.",
        f"مبردات {b[1]} في {an}", body, ld(title, url, an, items), foot_links())

def pages():
    out = [home()]
    for gi in range(len(GOVS)):
        gs = GOVS[gi][0]
        out.append(gov(gi))
        for ai in range(len(GOVS[gi][2])):
            out.append(area(gi, ai))
        _bl = [b for b in BRANDS if (gs, b[0]) in _PIECES] if gs in PIECES_ONLY else BRANDS
        for b in _bl:
            out.append(brand_gov(gi, b))
            for ai in range(len(GOVS[gi][2])):
                out.append(brand_area(gi, ai, b))
    return out

def main(out_dir="."):
    import os
    n = 0
    for p, u, h in pages():
        fp = os.path.join(out_dir, p)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(h)
        n += 1
    print(n, "water-cooler pages")

if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
