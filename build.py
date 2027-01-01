#!/usr/bin/env python3
"""Bocode Games 홈페이지를 만든다: games/<게임>/game.json + img/ -> dist/
  uv run --with-requirements requirements.txt build.py            만들기
  uv run --with-requirements requirements.txt build.py --serve    만들고 http://localhost:8000 에서 보기
쓰는 방법은 README.md 에 있다."""
import html, json, pathlib, re, shutil, sys, tempfile

R = pathlib.Path(__file__).resolve().parent
O = R / "dist"
LN = [("en", "English"), ("ko", "한국어"), ("ja", "日本語")]
LANGS = [k for k, _ in LN]
SITE = json.loads((R / "site.json").read_text(encoding="utf-8"))
MAIL = SITE["email"]

# 모든 게임이 같이 쓰는 말
GO = {"en": "See the game", "ko": "게임 보러 가기", "ja": "ゲームを見る"}
NAV = {"en": ("Game", "Support", "Privacy"), "ko": ("게임 소개", "지원", "개인정보"), "ja": ("ゲーム紹介", "サポート", "プライバシー")}
MAILH = {"en": "Questions? Send us an email", "ko": "문의는 이메일로 보내 주시기 바랍니다", "ja": "ご質問はメールでどうぞ"}
# 홈과 게임 소개는 "~해요", 지원과 개인정보는 "~습니다"
MAILH_SOFT = dict(MAILH, ko="궁금한 점은 메일로 보내 주세요")
MORE = {"en": "More games", "ko": "다른 게임", "ja": "ほかのゲーム"}
LANGL = {"en": "Language", "ko": "언어", "ja": "言語"}
SUPPORT = {"en": "Support", "ko": "고객 지원", "ja": "サポート"}
PRIVACY = {"en": "Privacy Policy", "ko": "개인정보처리방침", "ja": "プライバシーポリシー"}
UPDATED = {"en": "Last updated: ", "ko": "최종 수정일: ", "ja": "最終更新日: "}
ASK = {"en": ("Still need help?", "Email us"), "ko": ("추가 문의", "이메일 보내기"), "ja": ("解決しませんか？", "メールを送る")}
SHOT = {"en": "Game screen", "ko": "게임 화면", "ja": "ゲーム画面"}

CSS = """@font-face{font-family:Jua;src:url(/font/jua.woff2) format("woff2");font-display:swap}@font-face{font-family:Mochiy;src:url(/font/mochiy.woff2) format("woff2");font-display:swap}@font-face{font-family:Round;src:url(/font/round-400.woff2) format("woff2");font-display:swap}@font-face{font-family:Round;font-weight:700;src:url(/font/round-700.woff2) format("woff2");font-display:swap}
*{box-sizing:border-box;min-width:0}html{color-scheme:light;background:#1d0f45}body{margin:0;font:17px/1.65 -apple-system,system-ui,"Apple SD Gothic Neo","Hiragino Sans",sans-serif;color:#2b1747;background:var(--h1);word-break:keep-all;overflow-wrap:break-word;overflow-x:clip}:lang(ja){word-break:normal;word-break:auto-phrase}
h1,h2,.st p,.card p{text-wrap:pretty}h2.d{text-wrap:balance}h1,h2.d,.j,.more h3{font-family:Jua,sans-serif;font-weight:400;line-height:1.15;margin:0}:lang(ja) h1,:lang(ja) h2.d,:lang(ja) .more h3{font-family:Mochiy,sans-serif}.j{font-family:Jua,sans-serif!important}p{margin:0}img{display:block}a{color:#8a1f6d}
.pad{padding-inline:max(5vw,20px)}.in{max-width:1160px;margin:auto}.in.n{max-width:860px}.bar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:4px 18px;padding-block:16px}.bar a{color:#fff;text-decoration:none;display:inline-block;padding:9px 0;margin-right:18px}.bar .j{font-size:22px}.bar a:hover,.bar a[aria-current]{text-decoration:underline;text-underline-offset:6px}
nav{display:flex;gap:4px 20px;flex-wrap:wrap}.nv{text-decoration:none;padding:9px 0}.nv[aria-current],.nv:hover{text-decoration:underline;text-underline-offset:6px}select{font:inherit;font-size:16px;color:#fff;appearance:none;-webkit-appearance:none;background:#ffffff1f url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 8'%3E%3Cpath d='M1 1.5l5 5 5-5' fill='none' stroke='%23fff' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E") right 14px center/12px no-repeat;border:1px solid #ffffff80;border-radius:99px;padding:8px 36px 8px 16px;min-height:44px;cursor:pointer}option{color:#2b1747;background:#fff}
.hero{position:relative;overflow:hidden;color:#fff;background:linear-gradient(var(--s1),var(--s2) 38%,var(--s3) 62%,var(--s4) 82%)}.hero .pad{position:relative}.hero>svg{position:absolute;inset:0;width:100%;height:100%}.hero a{color:#fff}
.big{height:860px}.sun{position:absolute;left:66%;top:150px;width:520px;height:520px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(#ffe9b388 50%,transparent 70%);display:grid;place-items:center}.sun i{width:400px;height:400px;border-radius:50%;background:var(--hero) 50%/var(--zoom,100%)}
.t{padding-top:150px;max-width:540px}.t h1{font-size:clamp(50px,7.2vw,98px)}:lang(ja) .t h1{font-size:clamp(34px,4.6vw,60px)}.t p{font-size:21px;margin-top:16px}.go{display:flex;flex-wrap:wrap;gap:6px 22px;align-items:center;margin-top:26px}.go a{padding:11px 0}.hero .btn{background:#fff;color:#5a1f7a}.btn,.go .btn{display:inline-block;padding:13px 26px;border-radius:99px;text-decoration:none;font-weight:700}
.cast{position:absolute;bottom:52px;left:min(66%,calc(100% - 352px));transform:translateX(-50%);display:flex}.cast img{width:150px;height:150px;margin:0 -7px}.cast img:nth-child(3){transform:scale(1.25) translateY(-12px)}
.st{padding-block:76px}.st div.in{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}.st h2{font-size:clamp(32px,3.6vw,44px)}.st .in>p{font-size:18px}.st ul{list-style:none;padding:0;margin-top:52px;display:grid;grid-template-columns:repeat(4,1fr);gap:28px}.st li img{width:112px;height:112px;margin:0 0 10px -8px}.st h3{font-size:19px;line-height:1.35;margin:0 0 4px}
.more{padding-bottom:76px}.more h2{font-size:clamp(28px,3vw,36px);margin-bottom:20px}.more .in>a{display:flex;gap:20px;align-items:center;padding:20px;margin-bottom:14px;border-radius:24px;color:#fff;text-decoration:none;background:linear-gradient(100deg,var(--h1),var(--h3))}.more img{width:96px;height:96px;border-radius:22px;flex:none}.more h3{font-size:26px}footer{background:#1d0f45;color:#fff;padding-block:44px}footer a{color:#fff}footer h2{font-size:24px;margin-bottom:4px}footer small{display:block;margin-top:18px;font-size:14px;color:#cdbfee}
.sub{background:linear-gradient(var(--h1),var(--h2) 60%,var(--h3))}.top{display:flex;gap:20px;align-items:center;padding-block:26px 118px}.top img{width:88px;height:88px;border-radius:20px;flex:none}.top h1{font-size:clamp(30px,5vw,42px)}:lang(ja) .top h1{font-size:clamp(24px,4vw,34px)}.top p{margin-top:6px}.pals{position:absolute!important;right:max(5vw,calc(50% - 430px));bottom:20px;display:flex}.pals img{width:104px;height:104px;margin-left:-4px}.pals.w{right:max(5vw,calc(50% - 580px))}.sub>svg{height:120px;top:auto;bottom:-1px}
main,.st,.more{background:#fff3ea}main{padding-block:8px 64px}main.wide{padding-bottom:0}.card{background:#fff;border-radius:18px;padding:20px 22px;margin-bottom:12px}.card h2{font-size:18px;line-height:1.4;margin:0 0 4px}section:has(.doc){font-family:Round,-apple-system,system-ui,sans-serif}:lang(ja) section:has(.doc),section:lang(ja):has(.doc){font-family:-apple-system,system-ui,"Hiragino Sans",sans-serif}.doc~footer .in{max-width:860px}.doc~footer{padding-top:24px}:lang(ja) .row p{word-break:normal;text-wrap:wrap}main.doc{position:relative;padding-block:20px 0;background:linear-gradient(#efe6ff,#fde6f1 45%,#ffe9d6)}.doc .in{position:relative}.drift{position:absolute;inset:0;width:100%;height:100%}.doc>svg:last-child{display:block;position:relative;width:calc(100% + 2*max(5vw,20px));margin:-34px calc(-1*max(5vw,20px)) -1px;height:120px}
.sheet{background:#fff;border-radius:28px;padding:10px 36px;box-shadow:0 18px 50px -24px #5a1f7a59}.row{padding:26px 0;display:grid;grid-template-columns:220px 1fr;gap:6px 32px}.row+.row{border-top:1px solid #ece3f7}.row h2,.doc .ask h2{font:400 20px/1.4 Jua,sans-serif;margin:0;color:#5a1f7a;text-wrap:balance}:lang(ja) .row h2,:lang(ja) .doc .ask h2{font:400 17px/1.5 Mochiy,sans-serif}.row p{color:#3a2d52;line-height:1.75;text-wrap:pretty}.doc .ask{margin:20px 0 0;border-radius:28px;padding:28px 36px}.doc .ask h2{margin-bottom:6px}
.end{position:relative;display:flex;justify-content:center;margin-top:44px;z-index:1}.end img{width:min(120px,21vw);height:auto;margin:0 4px}.ask{background:#ffd98a}.ask .btn{margin-top:14px;background:#5a1f7a;color:#fff}.ask small{display:block;margin-top:8px;font-size:15px}
.shots{display:flex;gap:14px;overflow-x:auto;padding-bottom:20px;margin-bottom:10px;scroll-snap-type:x proximity}.shots img{width:210px;height:auto;border-radius:18px;flex:none;scroll-snap-align:start}
.band{padding-block:72px}.band h2{font-size:clamp(28px,3.6vw,42px);text-wrap:balance}.band .lead{font-size:18px;margin-top:12px;max-width:620px;text-wrap:pretty}.plum{background:#34186f;color:#fff}.peach{background:#ffd98a}.pink{background:#ffc4d6}.band img{max-width:none}.band+.band.cream{padding-top:72px}
ul.r{list-style:none;padding:0;margin:0}ul.worlds{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x proximity;margin-top:32px;padding:0 max(5vw,20px,calc(50% - 580px)) 14px;scroll-padding-inline:max(5vw,20px,calc(50% - 580px))}.worlds li{position:relative;flex:none;width:220px;aspect-ratio:9/15;border-radius:24px;overflow:hidden;background-size:cover;background-position:bottom;scroll-snap-align:start;color:#fff}.worlds h3{position:absolute;inset:0 0 auto;padding:18px 18px 40px;font-size:21px;line-height:1.25;background:linear-gradient(#1d0f45b3,transparent)}.worlds img{position:absolute;left:50%;bottom:10px;width:130px;height:130px;margin-left:-65px}
.gems{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;margin-top:40px!important}.make{display:flex;align-items:center;gap:10px;height:104px}.mini{display:grid;gap:2px;flex:none}.mini i{width:25px;height:25px;border-radius:6px}.mini i.c{background:#1d0f45 var(--gem) 50%/23px no-repeat}.make svg{width:18px;flex:none}.make>img{width:76px;height:76px;flex:none}@media(max-width:350px){:lang(ja) .band .line h3{font-size:10.5px!important}.mini i{width:11px!important;height:11px!important}.mini i.c{background-size:10px!important}.make>img{width:40px!important;height:40px!important}}@media(max-width:1060px){.gems{grid-template-columns:1fr 1fr}}.band h3{font-family:Jua,sans-serif;font-weight:400;font-size:21px;line-height:1.3;margin:0}:lang(ja) .band h3{font-family:Mochiy,sans-serif;font-size:18px}.band li p{margin-top:4px}
.line{display:grid;grid-template-columns:repeat(4,1fr);gap:26px 16px;margin-top:36px!important;text-align:center}.line img{width:140px;height:140px;margin:0 auto 6px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}.duo .ph{width:min(300px,80%);border-radius:28px;margin:auto}.duo.flip .ph{order:2}.relics{display:grid;grid-template-columns:repeat(3,1fr);gap:20px 12px;margin-top:30px!important;text-align:center;font-size:15px;line-height:1.35}.relics img{width:min(84px,100%);height:auto;margin:0 auto 6px}
.wear{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:32px;justify-items:center}.wear img{width:min(150px,100%);height:auto}.boards{display:flex;justify-content:center;gap:16px;margin-top:30px}.boards img{width:min(200px,calc(33.3% - 11px));height:auto;border-radius:16px}
.trio{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin-top:32px!important}.trio img{width:72px;height:72px;object-fit:contain;margin-bottom:12px}.note{text-align:center;padding-bottom:36px}.note .lead{margin-inline:auto}.note .f{display:flex;justify-content:center;margin-top:26px}.note .f img{width:min(120px,19vw);height:auto}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;max-width:960px;margin:auto}.three img{width:100%;height:auto;border-radius:24px}.shotband{padding-block:20px 8px}
a:focus-visible,select:focus-visible{outline:3px solid #ffd43b;outline-offset:3px}.js section[lang]{display:none}.js section[lang].on{display:block}
@media(max-width:760px){.sheet{padding:4px 22px;border-radius:24px}.row{grid-template-columns:1fr;padding:22px 0}.doc .ask{padding:24px 22px;border-radius:24px}.doc>svg:last-child{height:80px;margin-top:-24px}.end{margin-top:34px}.band{padding-block:52px}.gems{grid-template-columns:1fr 1fr;gap:30px 16px}.make{height:80px;gap:4px}.mini i{width:14px;height:14px;border-radius:4px}.mini i.c{background-size:13px}.make svg{width:11px}.make>img{width:48px;height:48px}.worlds li{width:158px}.worlds img{width:108px;height:108px;margin-left:-54px}.worlds h3{font-size:18px}.line{gap:22px 6px}.line img{width:min(82px,100%);height:auto}.band .line h3{font-size:15px}:lang(ja) .band .line h3{font-size:12px;letter-spacing:-.04em;white-space:nowrap}.duo{grid-template-columns:1fr;gap:32px}.duo .ph,.duo.flip .ph{order:2;width:min(260px,76%)}.wear{gap:4px}.trio{grid-template-columns:1fr;gap:24px}.trio li{display:grid;grid-template-columns:60px 1fr;column-gap:16px}.trio img{width:56px;height:56px;grid-row:1/3;margin:0}.three{display:flex;overflow-x:auto;gap:14px;margin-right:calc(-1*max(5vw,20px));padding-bottom:8px;scroll-snap-type:x proximity}.three img{width:220px;flex:none;border-radius:18px;scroll-snap-align:start}.star{display:none}.pals img{width:62px;height:62px}.pals{bottom:12px;right:14px}.big{height:800px}.sun,.cast{left:50%}.sun{top:350px;width:340px;height:340px}.sun i{width:264px;height:264px}.t{padding-top:26px}.t p{font-size:19px;margin-top:10px}.go{margin-top:18px}.cast{bottom:38px}.cast img{width:94px;height:94px;margin:0 -9px}.st{padding-block:48px}.st div.in{grid-template-columns:1fr;gap:14px}.st ul{grid-template-columns:1fr 1fr;gap:26px 18px;margin-top:34px}.st li img{width:92px;height:92px}.top{padding-block:14px 84px}.top img{width:72px;height:72px;border-radius:17px}.sub>svg{height:80px}.bar a{margin-right:14px}}"""
JS = """(function(){var d=document,r=d.documentElement,L=['en','ko','ja'];r.className='js';function get(){var h=location.hash.slice(1);if(L.indexOf(h)>=0)return h;var n=(navigator.language||'en').slice(0,2);return L.indexOf(n)>=0?n:'en'}
function set(l){r.lang=l;d.querySelectorAll('section[lang]').forEach(function(s){var on=s.lang===l;s.classList.toggle('on',on);if(on)d.title=s.dataset.t});d.querySelectorAll('select').forEach(function(x){x.value=l})}
d.querySelectorAll('select').forEach(function(x){x.onchange=function(){history.replaceState(null,'','#'+x.value);set(x.value);scrollTo(0,0)}});addEventListener('hashchange',function(){set(get());scrollTo(0,0)});set(get());
var v=(location.search.match(/[?&]v=([\\d.]+)/)||[])[1];if(v)d.querySelectorAll('.ask .btn').forEach(function(a){a.href+='%20'+v})})()"""
def cloud(x, y, s): return '<g transform="translate(%d %d) scale(%s)"><circle r="34"/><circle cx="42" cy="-20" r="44"/><circle cx="92" cy="-4" r="36"/><rect x="-34" y="-4" width="162" height="38" rx="19"/></g>' % (x, y, s)
STARS = "".join('<circle cx="%d" cy="%d" r="%s"/>' % (x, y, 1 + i % 3 * .7) for i in range(60) for x, y in [((i * 197) % 1280, (i * 83) % 330)] if not (x < 600 and y > 180))
SKY = '<svg class="sky" viewBox="0 0 1280 860" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="star" fill="#fff" opacity=".8">%s</g><g fill="#fff" opacity=".5">%s</g></svg>' % (STARS, cloud(60, 690, 1.9) + cloud(420, 700, 1.6) + cloud(960, 690, 1.9))
FLOOR = '<svg viewBox="0 0 1280 860" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g fill="#fff3ea">%s<rect y="815" width="1280" height="46"/></g></svg>' % "".join(cloud(x, 800 + (x // 90) % 3 * 12, 1.7) for x in range(-60, 1300, 185))
EDGE = '<svg viewBox="0 0 1280 120" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g fill="#fff3ea">%s<rect y="96" width="1280" height="24"/></g></svg>' % "".join(cloud(x, 84 + (x // 90) % 3 * 8, 1) for x in range(-30, 1300, 112))

esc = html.escape
def t(s):
    """본문 글: {mail} 과 https 주소를 링크로 바꾼다"""
    s = esc(s).replace("{mail}", '<a href="mailto:%s">%s</a>' % (MAIL, MAIL))
    return re.sub(r"(https://[^\s<]+)", r'<a href="\1">\1</a>', s)

def check(slug, g):
    """빠진 번역, 없는 그림, 남은 TODO 를 공개 전에 잡는다"""
    bad = []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) or slug in ("font", "img"): bad.append("폴더 이름은 영어 소문자, 숫자, - 만 써요")
    def walk(v, path):
        if isinstance(v, dict):
            if set(v) & set(LANGS):
                miss = [k for k in LANGS if k not in v or v[k] == ""]
                if miss: bad.append("%s 에 %s 가 없어요" % (path, ", ".join(miss)))
            for k, x in v.items(): walk(x, path + "." + k)
        elif isinstance(v, list):
            for i, x in enumerate(v): walk(x, "%s[%d]" % (path, i))
        elif isinstance(v, str):
            if "TODO" in v or "YYYY" in v: bad.append("%s 를 아직 쓰지 않았어요" % path)
            if re.search(r"\.(png|jpe?g|webp|svg)$", v) and not v.startswith("http") and not (R / "games" / slug / "img" / v).is_file(): bad.append("%s 그림이 없어요: img/%s" % (path, v))
    walk(g, slug)
    if bad: sys.exit("멈췄어요. 고칠 곳:\n  " + "\n  ".join(bad))

def load(slug):
    f = R / "games" / slug / "game.json"
    if not f.is_file(): sys.exit("없는 게임이에요: " + str(f))
    try: g = json.loads(f.read_text(encoding="utf-8"))
    except ValueError as e: sys.exit("%s 를 읽을 수 없어요: %s" % (f, e))
    check(slug, g); g["slug"] = slug
    return g

def style(g):
    c = g["colors"]
    v = ["--s%d:%s" % (i + 1, x) for i, x in enumerate(c["sky"])] + ["--h%d:%s" % (i + 1, x) for i, x in enumerate(c["header"])]
    return ";".join(v + ["--hero:url(%s)" % img(g, g["hero"]["image"]), "--zoom:%s%%" % g["hero"].get("zoom", 100)])
def img(g, f): return "/%s/img/%s" % (g["slug"], f)
def pics(g, fs): return "".join('<img src="%s" alt="">' % img(g, f) for f in fs)
DRIFT = '<svg class="drift" viewBox="0 0 1280 1500" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><g fill="#fff">%s</g></svg>' % "".join('<g opacity="%s">%s</g>' % (o, cloud(x, y, s)) for x, y, s, o in [(20, 190, 1.7, .75), (1090, 90, 1.3, .6), (1120, 560, 2, .7), (-40, 720, 1.4, .6), (60, 1180, 1.9, .7), (1060, 1120, 1.5, .6)])
def lang(k): return '<select aria-label="%s">%s</select>' % (LANGL[k], "".join('<option value="%s"%s>%s</option>' % (a, " selected" if a == k else "", b) for a, b in LN))
def bar(k): return '<div class="bar"><a class="j" href="/#%s">%s</a>%s</div>' % (k, esc(SITE["studio"]), lang(k))
def foot(k, soft=False): return '<footer class="pad"><div class="in"><h2 class="d">%s</h2><p>%s</p><small>© 2027 %s</small></div></footer>' % ((MAILH_SOFT if soft else MAILH)[k], t("{mail}"), esc(SITE["owner"]))
def stores(g): return "".join('<a class="btn" href="%s">%s</a>' % (esc(s["url"]), esc(s["name"])) for s in g["stores"])

def doc(path, desc, g, secs):
    share = '<meta property="og:image" content="%s%s">' % (SITE["url"], img(g, g["share_image"])) if g.get("share_image") else ""
    out = O / path; out.parent.mkdir(parents=True, exist_ok=True)
    body = "\n".join('<section id="%s" lang="%s" data-t="%s">%s</section>' % (k, k, esc(ti), b) for k, ti, b in secs)
    out.write_text('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><meta name="description" content="%s"><meta property="og:title" content="%s">%s<meta name="theme-color" content="%s"><link rel="icon" href="%s"><style>%s</style></head><body style="%s">%s<script>%s</script></body></html>\n' % (esc(secs[0][1]), esc(desc), esc(secs[0][1]), share, g["colors"]["header"][0], img(g, g["icon"]), CSS, esc(style(g)), body, JS), encoding="utf-8")

def home(k, g, rest):
    u = lambda f: "/%s/%s#%s" % (g["slug"], f, k)
    feats = "".join('<li>%s<h3>%s</h3><p>%s</p></li>' % ('<img src="%s" alt="" loading="lazy">' % img(g, f["icon"]) if f["icon"] else "", esc(f["title"][k]), esc(f["text"][k])) for f in g["features"])
    more = "".join('<a href="/%s/#%s" style="%s"><img src="%s" alt=""><div><h3>%s</h3><p>%s</p></div></a>' % (x["slug"], k, esc(style(x)), img(x, x["icon"]), esc(x["name"][k]), esc(x["tagline"][k])) for x in rest)
    if more: more = '<div class="more pad"><div class="in"><h2 class="d">%s</h2>%s</div></div>' % (MORE[k], more)
    return '<div class="hero big">%s<div class="sun"><i></i></div>%s<div class="pad"><div class="in">%s<div class="t"><h1>%s</h1><p>%s</p><div class="go"><a class="btn" href="%s">%s</a><a href="%s">%s</a><a href="%s">%s</a></div></div></div></div><div class="cast">%s</div></div><div class="st pad"><div class="in"><h2 class="d">%s</h2><p>%s</p></div><ul class="in">%s</ul></div>%s%s' % (
        SKY, FLOOR, bar(k), esc(g["name"][k]), esc(g["tagline"][k]), u(""), GO[k], u("support.html"), NAV[k][1], u("privacy.html"), NAV[k][2], pics(g, g["cast"]), esc(g["headline"][k]), esc(g["intro"][k]), feats, more, foot(k, True))

FILES = [("", "game"), ("support.html", "support"), ("privacy.html", "privacy")]
def page(cur, k, g, h, sub, body, wide=False):
    body = "<main class=\"wide\">%s</main>" % body if wide else '<main class="pad doc">%s<div class="in n">%s</div><div class="end">%s</div>%s</main>' % (DRIFT, body, pics(g, g["cast"]), EDGE.replace("#fff3ea", "#1d0f45"))
    nav = "".join('<a class="nv" href="/%s/%s#%s"%s>%s</a>' % (g["slug"], f, k, ' aria-current="page"' if f == cur else "", n) for (f, _), n in zip(FILES, NAV[k]))
    return '<div class="hero sub">%s<div class="pad"><div class="%s">%s<nav>%s</nav><div class="top"><img src="%s" alt=""><div><h1>%s</h1><p>%s</p></div></div></div></div><div class="pals%s">%s</div></div>%s%s' % (EDGE if wide else EDGE.replace("#fff3ea", "#efe6ff"), "in" if wide else "in n", bar(k), nav, img(g, g["icon"]), esc(h), esc(sub), " w" if wide else "", pics(g, g["pals"][dict(FILES)[cur]]), body, foot(k, cur == ""))
def row(a, b): return '<div class="row"><h2>%s</h2><p>%s</p></div>' % (esc(a), t(b))
def card(a, b): return '<div class="card"><h2>%s</h2><p>%s</p></div>' % (esc(a), t(b))

ARROW = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h13M10 4l6 6-6 6" fill="none" stroke="#ffd98a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def sections(g, k):
    """소개 페이지의 콘텐츠 구역. 종류와 쓰는 칸은 README.md 에 있다"""
    out = []
    for s in g.get("sections", []):
        kind, items = s["type"], s.get("items", [])
        head = '<h2 class="d">%s</h2>' % esc(s["title"][k]) + ('<p class="lead">%s</p>' % esc(s["text"][k]) if s.get("text") else "")
        pic = lambda f, a="": '<img src="%s" alt="%s" loading="lazy">' % (img(g, f), a)
        li = lambda x: "<li>%s<h3>%s</h3>%s</li>" % (pic(x["image"]), esc(x["name"][k]), "<p>%s</p>" % esc(x["text"][k]) if x.get("text") else "")
        if kind == "worlds":
            row = "".join('<li style="background-image:url(%s)"><h3>%s</h3>%s</li>' % (img(g, x["image"]), esc(x["name"][k]), pic(x["character"])) for x in items)
            out.append('<div class="band %s"><div class="pad"><div class="in">%s</div></div><ul class="r worlds" tabindex="0" aria-label="%s">%s</ul></div>' % (s["band"], head, esc(s["title"][k]), row)); continue
        if kind == "gems":
            def mini(x):
                w = max(map(len, x["shape"]))
                return '<span class="mini" style="grid-template-columns:repeat(%d,auto);--gem:url(%s)">%s</span>' % (w, img(g, x["gem"]), "".join('<i class="c"></i>' if c == "#" else "<i></i>" for line in x["shape"] for c in line.ljust(w, ".")))
            body = head + '<ul class="r gems">%s</ul>' % "".join('<li><div class="make">%s%s%s</div><h3>%s</h3><p>%s</p></li>' % (mini(x), ARROW, pic(x["result"]), esc(x["name"][k]), esc(x["text"][k])) for x in items)
        elif kind == "lineup": body = head + '<ul class="r line">%s</ul>' % "".join(map(li, items))
        elif kind == "trio": body = head + '<ul class="r trio">%s</ul>' % "".join(map(li, items))
        elif kind == "phone":
            rel = '<ul class="r relics">%s</ul>' % "".join("<li>%s%s</li>" % (pic(x["image"]), esc(x["name"][k])) for x in items) if items else ""
            body = '<div class="duo%s"><img class="ph" src="%s" width="560" height="1217" style="height:auto" loading="lazy" alt="%s"><div>%s%s</div></div>' % (" flip" if s.get("flip") else "", img(g, s["image"][k]), esc(s["title"][k]), head, rel)
        elif kind == "outfits": body = head + '<div class="wear">%s</div>' % "".join(map(pic, s["images"])) + ('<div class="boards">%s</div>' % "".join(map(pic, s["boards"])) if s.get("boards") else "")
        elif kind == "note": body = '<div class="note">%s<div class="f">%s</div></div>' % (head, "".join(map(pic, s.get("images", []))))
        else: sys.exit("%s: 모르는 구역 종류예요: %s" % (g["slug"], kind))
        out.append('<div class="band pad %s"><div class="in">%s</div></div>' % (s["band"], body))
    return "".join(out)

def game_pages(g):
    s, n = g["slug"], g["name"]
    full = bool(g.get("sections"))
    def intro(k):
        shots = "".join('<img src="%s" width="420" height="913" alt="%s %d">' % (img(g, f), SHOT[k], i + 1) for i, f in enumerate(g["screenshots"][k]))
        if shots: shots = '<div class="three" tabindex="0" role="group" aria-label="%s">%s</div>' % (SHOT[k], shots)
        buy = stores(g)
        if buy: buy = '<div class="card ask go">%s</div>' % buy
        if full: return '<div class="pad shotband"><div class="in">%s%s</div></div>%s' % (buy, shots, sections(g, k))
        return buy + shots + "".join(card(f["title"][k], f["text"][k]) for f in g["features"])
    def help_(k):
        ask = '<div class="card ask"><h2>%s</h2><p>%s</p><a class="btn" href="mailto:%s?subject=%s">%s</a><small>%s</small></div>' % (ASK[k][0], esc(g["support"]["contact"][k]), MAIL, n["en"].replace("&", "%26").replace(" ", "%20"), ASK[k][1], MAIL)
        return '<div class="sheet">%s</div>' % "".join(row(x["q"][k], x["a"][k]) for x in g["support"]["faq"]) + ask
    doc(s + "/index.html", g["tagline"]["en"], g, [(k, n[k], page("", k, g, n[k], g["tagline"][k], intro(k), full)) for k in LANGS])
    doc(s + "/support.html", n["en"] + " support", g, [(k, SUPPORT[k] + " | " + n[k], page("support.html", k, g, SUPPORT[k], g["support"]["lead"][k], help_(k))) for k in LANGS])
    doc(s + "/privacy.html", n["en"] + " privacy policy", g, [(k, PRIVACY[k] + " | " + n[k], page("privacy.html", k, g, PRIVACY[k], UPDATED[k] + g["privacy"]["updated"], '<div class="sheet">%s</div>' % "".join(row(x["title"][k], x["text"][k]) for x in g["privacy"]["sections"]))) for k in LANGS])
    if (R / "games" / s / "img").is_dir(): shutil.copytree(R / "games" / s / "img", O / s / "img", dirs_exist_ok=True)
    # 직접 만든 페이지: games/<게임>/static/ 안의 파일은 그대로 /<게임>/ 에 올라가고, 같은 이름이면 위에서 만든 페이지를 바꾼다
    if (R / "games" / s / "static").is_dir(): shutil.copytree(R / "games" / s / "static", O / s, dirs_exist_ok=True)

def fonts():
    """제목에 쓰는 글자만 남긴 글꼴을 만든다"""
    from fontTools import merge, subset
    from fontTools.ttLib import TTFont
    txt = {ord(c) for p in O.rglob("*.html") for c in re.sub("<style>.*?</style>|<script>.*?</script>|<[^>]+>", "", p.read_text(encoding="utf-8"), flags=re.S)}
    def sub(src, dst, keep):
        o = subset.Options(); o.layout_features = []; o.notdef_outline = True
        f = TTFont(src); f.flavor = None; s = subset.Subsetter(o); s.populate(unicodes=keep); s.subset(f); f.save(dst); return str(dst)
    (O / "font").mkdir()
    with tempfile.TemporaryDirectory() as d:
        tmp, done = [], set()
        for f in sorted((R / "fonts").glob("jua*.woff2"), key=lambda p: ("latin" not in p.name, p.name)):
            keep = (txt & set(TTFont(f).getBestCmap())) - done
            if keep: done |= keep; tmp.append(sub(f, pathlib.Path(d) / ("%d.ttf" % len(tmp)), keep))
        m = merge.Merger().merge(tmp); m.flavor = "woff2"; m.save(O / "font/jua.woff2")
        f = TTFont(sub(R / "fonts/mochiy-ja.woff2", pathlib.Path(d) / "m.ttf", txt)); f.flavor = "woff2"; f.save(O / "font/mochiy.woff2"); ja = set(f.getBestCmap())
        for w in ("400", "700"):  # 나눔 글꼴은 줄이거나 고치면 원래 이름을 쓸 수 없어서 안쪽 이름을 바꾼다 (OFL)
            f = TTFont(sub(R / ("fonts/nanum-square-round-%s.woff2" % w), pathlib.Path(d) / "r.ttf", txt | set(range(32, 127))))
            for n in f["name"].names:
                if n.nameID in (1, 3, 4, 6, 16): n.string = "BocodeRound" + w
            f.flavor = "woff2"; f.save(O / ("font/round-%s.woff2" % w))
    shutil.copy(R / "fonts/LICENSE.txt", O / "font")
    titles = {"ko": done, "ja": ja}
    for g in GAMES:
        for k, have in titles.items():
            miss = {c for s in [g["name"][k], g["headline"][k]] + [x["title"][k] for x in g.get("sections", [])] for c in s if ord(c) > 127 and ord(c) not in have}
            if miss: print("알림: %s 제목의 %s 글자는 제목 글꼴에 없어서 기본 글꼴로 보여요: %s" % (g["slug"], k, "".join(sorted(miss))))

def build():
    global GAMES
    GAMES = [load(s) for s in SITE["games"]]
    left = [d.name for d in (R / "games").iterdir() if d.is_dir() and not d.name.startswith("_") and d.name not in SITE["games"]]
    if left: print("알림: site.json 의 games 에 없어서 올리지 않아요:", ", ".join(left))
    shutil.rmtree(O, ignore_errors=True); O.mkdir()
    first, rest = GAMES[0], GAMES[1:]
    doc("index.html", first["name"]["en"] + ": " + first["tagline"]["en"], first, [(k, first["name"][k] + " | " + SITE["studio"], home(k, first, rest)) for k in LANGS])
    for g in GAMES: game_pages(g)
    fonts()
    shutil.copytree(R / "root", O, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".gitkeep"))
    print("만들었어요:", ", ".join("/" + str(p.relative_to(O)) for p in sorted(O.rglob("*.html"))))

if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools, http.server
        print("http://localhost:8000 (끝내려면 Ctrl+C)")
        http.server.ThreadingHTTPServer(("127.0.0.1", 8000), functools.partial(http.server.SimpleHTTPRequestHandler, directory=O)).serve_forever()
