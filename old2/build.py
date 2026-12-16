import os, importlib.util, shutil
from PIL import Image

SRC = '/downloads/lammah/first/index.html'
OUT = '/downloads/lammah/old2/site'
IMGD = '/downloads/lammah/img'
WA = 'https://wa.me/966559654906'

spec = importlib.util.spec_from_file_location('prev', '/downloads/lammah/build.py')
prev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prev)
PAGES = prev.PAGES
IDEAS = prev.IDEAS
PIECES = prev.PIECES

raw = open(SRC, encoding='utf-8').read()
CSS = raw[raw.find('<style>') + 7: raw.find('</style>')]

EXTRA = '''
.cards.five{grid-template-columns:repeat(5,minmax(0,1fr))}
@media(max-width:1100px){.cards.five{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:700px){.cards.five{grid-template-columns:1fr}}
.ideas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.8vw,20px)}
@media(max-width:860px){.ideas{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.ideas{grid-template-columns:1fr}}
.idea{background:var(--paper-2);border:1px solid var(--line);border-radius:12px;padding:20px 22px}
.idea .n{font-size:10px;letter-spacing:.2em;color:var(--rose);font-weight:600}
.idea h3{font-size:1.04rem;margin-block:7px 5px}
.idea p{color:var(--ink-soft);font-size:.85rem;line-height:1.7}
.pieces{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-block-start:18px}
.pieces span{border:1px solid var(--line);background:var(--paper-2);border-radius:999px;padding:9px 20px;font-size:13.5px}
.pghero{background:linear-gradient(180deg,var(--paper-2) 0%,var(--tint-pink) 100%);text-align:center;padding-block:clamp(44px,6vw,74px)}
.pghero h1{font-size:clamp(1.9rem,4.6vw,3rem);color:var(--rose-deep)}
.pghero p{color:#5f5245;max-width:58ch;margin:14px auto 0;font-size:.98rem}
.prose{max-width:820px;margin-inline:auto;padding-block:clamp(34px,5vw,60px)}
.prose h2{font-size:clamp(1.2rem,2.5vw,1.55rem);margin-block:26px 8px;color:var(--rose-deep)}
.prose p{color:#5f5245;margin-block-end:10px}
.prose .q{font-weight:700;color:var(--ink);margin-block-start:22px}
.prose .soft{background:var(--paper-2);border:1px solid var(--line);border-radius:12px;padding:18px 22px;margin-block:18px}
.prose .soft h2{font-size:1.06rem;margin-block:0 6px}
.prose .updated{font-size:.8rem;color:var(--ink-soft);margin-block-start:24px}
.cta-row{text-align:center;margin-block-start:30px}
.navp{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-block-start:34px}
.navp a{border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:12.5px;color:var(--ink-soft)}
.navp a:hover{border-color:var(--rose);color:var(--rose-deep)}
.foot-links{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin-block:18px 10px}
.hero::after{display:block;content:"";position:absolute;inset:0;background:linear-gradient(to left,rgba(20,11,8,.9) 0%,rgba(20,11,8,.74) 34%,rgba(20,11,8,.34) 62%,rgba(20,11,8,.1) 88%)}
.hero h1,.hero p,.hero .eyebrow,.hero-phone{text-shadow:0 2px 18px rgba(0,0,0,.55)}
.objgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(18px,3.4vw,44px);align-items:center}
@media(max-width:820px){.objgrid{grid-template-columns:1fr}}
.objgrid figure{margin:0;border-radius:14px;overflow:hidden;background:var(--tint-sand);aspect-ratio:4/5}
.objgrid figure img{width:100%;height:100%;object-fit:cover}
.objitem{padding-block:16px;border-bottom:1px solid var(--line)}
.objitem:last-child{border-bottom:0}
.objitem .n{font-size:10px;letter-spacing:.2em;color:var(--rose);font-weight:600}
.objitem h4{margin:6px 0 4px;font-family:Amiri,serif;font-size:1.14rem;font-weight:700}
.objitem p{color:var(--ink-soft);font-size:.87rem;line-height:1.75}
'''

NAV = [('index.html', 'الرئيسية'), ('index.html#services', 'الخدمات'), ('index.html#samples', 'نماذج'),
       ('index.html#ideas', 'أفكار'), ('index.html#objects', 'مجسمات'), ('how-to-order.html', 'طريقة الطلب')]
FOOTP = [('index.html', 'الرئيسية'), ('about.html', 'من نحن'), ('how-to-order.html', 'طريقة الطلب'),
         ('faq.html', 'الأسئلة الشائعة'), ('shipping.html', 'الشحن'), ('returns.html', 'الاسترجاع'),
         ('terms.html', 'الشروط'), ('privacy.html', 'الخصوصية'), ('contact.html', 'تواصل')]

LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 3.2 36.8 20 20 36.8 3.2 20Z" fill="none" '
        'stroke="currentColor" stroke-width="1.6"/><path d="M15.4 12.8v12.6h9" fill="none" stroke="currentColor" '
        'stroke-width="2.4" stroke-linecap="square"/></svg>')
WAI = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.5 15.2L2 22l4.9-1.4A10 10 0 1 0 12 2Zm0 '
       '1.8a8.2 8.2 0 1 1-4.2 15.2l-.3-.2-2.9.8.8-2.8-.2-.3A8.2 8.2 0 0 1 12 3.8Zm-3.1 4c-.2 0-.5.1-.7.3-.3.3-.8.8-.8 1.9 0 1.1.8 2.2 1 '
       '2.4.1.2 1.6 2.5 3.9 3.4 1.9.8 2.3.6 2.7.6.4 0 1.3-.5 1.5-1.1.2-.5.2-1 .1-1.1 0-.1-.2-.2-.4-.3l-1.4-.7c-.2-.1-.4-.1-.5.1l-.7.9c-.1.2-.3.2-.5.1-.2-.1-.9-.3-1.7-1a6.4 '
       '6.4 0 0 1-1.2-1.5c-.1-.2 0-.3.1-.4l.4-.5c.1-.2.1-.3 0-.5l-.6-1.5c-.2-.4-.3-.4-.5-.4Z"/></svg>')


def header(active):
    nav = ''.join('<a href="%s">%s</a>' % (h, t) for h, t in NAV)
    return '''<div class="announce">كل الطلبات على واتساب · <span dir="ltr">055 965 4906</span></div>

<header>
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="لمة وورلد">%s<span>لمة وورلد</span></a>
    <nav>%s</nav>
    <div class="tools">
      <a class="pill pill-solid" href="%s" target="_blank" rel="noopener">%s<span>واتساب</span></a>
    </div>
  </div>
</header>''' % (LOGO, nav, WA, WAI)


def footer():
    links = ''.join('<a href="%s">%s</a>' % (h, t) for h, t in FOOTP)
    return '''<footer>
  <div class="wrap foot">
    <a class="brand" href="index.html">%s<span>لمة وورلد</span></a>
    <p>أفكار تجمعنا. وتفاصيل تعبّر عنك.</p>
    <div class="foot-links">%s</div>
    <small>© 2026 لمة وورلد — جميع الحقوق محفوظة.</small>
  </div>
</footer>

<a class="fab" href="%s" target="_blank" rel="noopener" aria-label="واتساب">%s</a>''' % (LOGO, links, WA, WAI)


def page(title, body, desc='لمة وورلد — طباعة على الملابس والطباعة ثلاثية الأبعاد وطباعة الأكواب والهدايا والتغليف.'):
    return '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#fbf6ea">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
<style>%s%s</style>
</head>
<body>
%s
%s
%s
</body>
</html>
''' % (title, desc, CSS, EXTRA, header(''), body, footer())


def card(img, name, text):
    return ('<a class="card" href="%s" target="_blank" rel="noopener"><figure><img decoding="async" src="img/%s" '
            'alt="%s"></figure><h3>%s</h3><p>%s</p><span class="pill">اطلب على واتساب</span></a>'
            % (WA, img, name, name, text))


SERVICES = [
    ('l-print.webp', 'طباعة على الملابس', 'تيشيرتات، هوديز وقطع مخصّصة. أرسل التصميم واللون والمقاس والكمية.'),
    ('l-obj.webp', 'الطباعة ثلاثية الأبعاد', 'مجسّمات وقطع حسب الطلب. أرسل صورة أو ملف التصميم والأبعاد والاستخدام.'),
    ('l-mugs.webp', 'طباعة على الأكواب', 'أكواب بتصميمك للأفراد والمناسبات والهدايا. أخبرنا بالتصميم والعدد.'),
    ('l-gift.webp', 'الهدايا والتغليف', 'هدايا مخصّصة ولمسات تغليف تناسب مناسبتك. شاركنا فكرتك والكمية والموعد.'),
    ('l-tees.webp', 'طلبات خاصة للمشاريع', 'فكرة مختلفة أو كمية خاصة؟ أرسل متطلباتك ونراجع معك إمكانية التنفيذ.'),
]
SAMPLES = [
    ('l-tee.webp', 'تيشيرت بطباعة فنية', 'مساحة لفكرتك ورسمتك، مطبوعة على قطعة مريحة.'),
    ('l-tees.webp', 'تشكيلة قطع مطبوعة', 'أكثر من تصميم في طلب واحد، بمقاسات وألوان مختلفة.'),
    ('l-print.webp', 'طبعة كبيرة على الصدر', 'رسمة واضحة بتفاصيل دقيقة وألوان ثابتة.'),
]
OBJECTS = [
    ('01', 'قطعة ديكور بإضاءة', 'شكل أسطواني بتفاصيل نباتية وفتحات إضاءة دقيقة.'),
    ('02', 'سطح مطبوع بالكامل', 'الطبعة تلتف على القطعة كلها، مش على وش واحد بس.'),
    ('03', 'قطعة تصلح كتذكار', 'مناسبة للهدايا والديكور وتُطلب بمقاس أو لون مختلف.'),
]


def home_body():
    svc = ''.join(card(*s) for s in SERVICES)
    smp = ''.join(card(*s) for s in SAMPLES)
    obj = ''.join('<div class="objitem"><span class="n">%s</span><h4>%s</h4><p>%s</p></div>' % o for o in OBJECTS)
    ideas = ''.join('<div class="idea"><span class="n">%s</span><h3>%s</h3><p>%s</p></div>' % i for i in IDEAS)
    pieces = ''.join('<span>%s</span>' % p for p in PIECES)
    return '''<section class="hero">
  <img decoding="async" src="img/l-hero.webp" alt="تيشيرت مطبوع من لمة وورلد">
  <div class="hero-in wrap">
    <div class="eyebrow">طباعة مخصّصة · هدايا · مجسّمات</div>
    <h1>فكرتك <em>تبدأ</em> هنا</h1>
    <p>نطبع على الملابس والأكواب، نعمل المجسّمات، ونغلّف الهدايا. تفاصيل تشبهك من أول قطعة لآخر تفصيلة.</p>
    <div class="hero-actions">
      <a class="pill pill-solid" href="%s" target="_blank" rel="noopener">اطلب على واتساب</a>
      <a class="pill" href="#services">شوف الخدمات</a>
      <span class="hero-phone" dir="ltr">055 965 4906</span>
    </div>
  </div>
</section>

<section id="services">
  <div class="wrap">
    <div class="head">
      <div class="eyebrow">Services</div>
      <h2>خمس خدمات. ورشة واحدة.</h2>
      <p>اضغط الخدمة، ويفتح واتساب نكمل عليه التفاصيل.</p>
    </div>
    <div class="cards five">%s</div>
  </div>
</section>

<section id="samples">
  <div class="wrap">
    <div class="head">
      <div class="eyebrow">Samples</div>
      <h2>اختر نقطة البداية</h2>
      <p>نماذج الملابس: تصوّرات توضيحية للتصاميم، وليست صور منتجات جاهزة. تُراجع الخامة والمقاس ومكان الطباعة قبل التأكيد.</p>
    </div>
    <div class="cards" style="grid-template-columns:repeat(3,minmax(0,1fr))">%s</div>
  </div>
</section>

<section id="ideas">
  <div class="wrap">
    <div class="head">
      <div class="eyebrow">Ideas</div>
      <h2>أفكار أخرى للتخصيص</h2>
      <p>تسعة اتجاهات للطباعة على الملابس، اختر الأقرب لذوقك أو ابعتلنا فكرتك.</p>
    </div>
    <div class="ideas">%s</div>
  </div>
</section>

<section id="objects">
  <div class="wrap">
    <div class="head">
      <div class="eyebrow">3D</div>
      <h2>إبداعات ثلاثية الأبعاد</h2>
      <p>مجسّمات تراثية وقطع ديكور وتذكارات بطابعك. الصور تصوّرات توضيحية للإلهام، وليست صور أعمال منفّذة.</p>
    </div>
    <div class="objgrid">
      <figure><img decoding="async" src="img/l-obj.webp" alt="قطعة ديكور مطبوعة ثلاثية الأبعاد"></figure>
      <div>%s</div>
    </div>
  </div>
</section>

<section id="pieces">
  <div class="wrap">
    <div class="head">
      <div class="eyebrow">Pieces</div>
      <h2>أنواع القطع في الطلب</h2>
      <p>للقطع الأخرى، أرسل صورتها أو تفاصيلها في الملاحظات لنراجع إمكانية التخصيص معك.</p>
    </div>
    <div class="pieces">%s</div>
    <div class="cta-row"><a class="pill pill-solid" href="%s" target="_blank" rel="noopener">اطلب من لمة</a></div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <div class="head">
      <div class="eyebrow">How it works</div>
      <h2>ثلاث خطوات. من غير لف ودوران.</h2>
    </div>
    <div class="steps">
      <div class="step"><span class="n">01</span><h4>اختر ما تحتاجه</h4><p>نوع القطعة أو الخدمة، والكمية المناسبة لك.</p></div>
      <div class="step"><span class="n">02</span><h4>شاركنا فكرتك</h4><p>تصميمك أو تفاصيل الفكرة والمقاسات المطلوبة.</p></div>
      <div class="step"><span class="n">03</span><h4>راجع عرضك</h4><p>التوفّر والمواصفات والتكلفة ووقت التجهيز، قبل التأكيد.</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="quote">
      <div class="eyebrow">Lammah World</div>
      <h2>نبدأها معًا.</h2>
      <p>اكتب لنا ما تحتاجه، وسنرشدك لأفضل طريقة للطلب.</p>
      <a class="pill pill-solid" href="%s" target="_blank" rel="noopener">افتح واتساب</a>
      <span class="phone">055 965 4906</span>
    </div>
  </div>
</section>''' % (WA, svc, smp, ideas, obj, pieces, WA, WA)


def prose(title, lead, blocks, extra=''):
    parts = ['<div class="pghero"><h1>%s</h1><p>%s</p></div>' % (title, lead), '<div class="prose">']
    for blk in blocks:
        k = blk[0]
        if k == 'h2':
            parts.append('<h2>%s</h2>' % blk[1])
        elif k == 'p':
            parts.append('<p>%s</p>' % blk[1])
        elif k == 'soft':
            parts.append('<div class="soft">%s</div>' % blk[1])
        elif k == 'qa':
            parts.append('<p class="q">%s</p><p>%s</p>' % (blk[1], blk[2]))
        elif k == 'upd':
            parts.append('<p class="updated">%s</p>' % blk[1])
    parts.append(extra)
    parts.append('<div class="cta-row"><a class="pill pill-solid" href="%s" target="_blank" rel="noopener">ابدأ طلبك على واتساب</a></div>' % WA)
    parts.append('</div>')
    return '\n'.join(parts)


def prepare_images():
    d = os.path.join(OUT, 'img')
    os.makedirs(d, exist_ok=True)
    for f in ['l-gift', 'l-green', 'l-hero', 'l-mug', 'l-mugs', 'l-obj', 'l-print', 'l-tee', 'l-tees']:
        shutil.copy(os.path.join(IMGD, f + '.webp'), os.path.join(d, f + '.webp'))
    src = Image.open(os.path.join(IMGD, 'l-obj.webp'))
    w, h = src.size
    src.crop((0, 0, w, int(h * 0.62))).save(os.path.join(d, 'obj-a.webp'), 'WEBP', quality=88)
    src.crop((0, 0, w, int(h * 0.34))).save(os.path.join(d, 'obj-b.webp'), 'WEBP', quality=88)
    src.crop((0, int(h * 0.55), w, h)).save(os.path.join(d, 'obj-c.webp'), 'WEBP', quality=88)


def main():
    os.makedirs(OUT, exist_ok=True)
    prepare_images()
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(
        page('لمة وورلد | طباعة على الملابس والمجسمات والهدايا', home_body()))
    for fn, (title, active, h1, lead, intro, blocks) in PAGES.items():
        extra = '<div class="navp">%s</div>' % ''.join(
            '<a href="%s">%s</a>' % (h, t) for h, t in FOOTP if h != fn)
        open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(page(title, prose(h1, intro, blocks, extra)))
    print(sorted(os.listdir(OUT)))


if __name__ == '__main__':
    main()
