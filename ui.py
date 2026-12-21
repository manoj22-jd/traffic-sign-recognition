"""Shared premium styling: animated intro, page banner, cards."""
import streamlit as st

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700&family=Space+Grotesk:wght@500;700&display=swap');
html,body,p,li,label,button,input{font-family:'Manrope',sans-serif}
h1,h2,h3,.title,.intro,.card b{font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.01em}
[data-testid="stAppViewContainer"]{background:
 linear-gradient(#ffffff06 1px,transparent 1px) 0 0/44px 44px,
 linear-gradient(90deg,#ffffff06 1px,transparent 1px) 0 0/44px 44px,
 radial-gradient(800px 520px at 90% -5%,#ff7a1833,transparent 65%),
 radial-gradient(900px 600px at -10% 40%,#3b5bff30,transparent 65%),#070b18}
[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1180px;padding-top:3.5rem}
h2,h3{padding-left:.9rem!important;position:relative}
h2::before,h3::before{content:"";position:absolute;left:0;top:22%;bottom:22%;width:4px;border-radius:4px;background:linear-gradient(#ffb020,#ff4d5e)}
[data-testid="stAlertContainer"] h3{padding-left:0!important}[data-testid="stAlertContainer"] h3::before{display:none}
hr{border:0!important;height:1px;background:linear-gradient(90deg,transparent,#3a4a80,transparent)}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#0d142c,#070b18);border-right:1px solid #1d2746}
[data-testid="stSidebarNav"]::before{content:"◆ TRUST LAB";display:block;margin:0 1.2rem 1rem;font:700 1.1rem 'Space Grotesk';color:#ffb020;letter-spacing:.12em}
[data-testid="stSidebarNav"] a{border-radius:12px;padding:.55rem .8rem;margin-bottom:.25rem;transition:.2s}
[data-testid="stSidebarNav"] a:hover{background:#ffffff0d;transform:translateX(4px)}
[data-testid="stSidebarNav"] a[aria-current="page"]{background:linear-gradient(90deg,#ffb02030,#ff4d5e14);box-shadow:inset 3px 0 #ffb020}
[data-testid="stSidebarNav"] li:first-child a span{display:none}
[data-testid="stSidebarNav"] li:first-child a::after{content:"Home";font-size:.875rem}
.hero{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:space-between;gap:2rem;padding:3rem;border-radius:28px;border:1px solid #ffffff1f;background:linear-gradient(115deg,#18234a 0%,#111936 55%,#2b1a2b 100%);box-shadow:0 30px 70px #0009,inset 0 1px #ffffff1a;margin-bottom:1.5rem;animation:rise .8s ease both}
.hero::after{content:"";position:absolute;left:0;right:0;bottom:14px;height:3px;opacity:.6;background:repeating-linear-gradient(90deg,#ffb020 0 34px,transparent 34px 62px);animation:road 1.2s linear infinite}
.hero .tag{display:inline-block;padding:.3rem .8rem;border-radius:99px;border:1px solid #ffb02066;background:#ffb02014;color:#ffc14d;font-size:.7rem;font-weight:700;letter-spacing:.22em}
.hero .title{font-size:clamp(2rem,3.8vw,3.3rem);font-weight:700;line-height:1.1;margin:.9rem 0 .6rem;background:linear-gradient(90deg,#fff 30%,#ffd48a 70%,#ff7a68);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{color:#aeb8d6;margin:0}
.signs{display:flex;gap:1rem;flex-shrink:0}
.signs svg{width:88px;height:88px;animation:float 3.5s ease-in-out infinite;filter:drop-shadow(0 14px 20px #000b)}
.signs svg:nth-child(2){animation-delay:.6s}.signs svg:nth-child(3){animation-delay:1.2s}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;margin-bottom:1.2rem}
.card{padding:1.4rem;border-radius:20px;background:linear-gradient(160deg,#ffffff12,#ffffff03);border:1px solid #ffffff17;transition:.25s;animation:rise 1s ease both}
.card:hover{transform:translateY(-8px);border-color:#ffb020;box-shadow:0 18px 36px #ffb02026}
.card i{display:inline-grid;place-items:center;width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#ffb020,#ff4d5e);color:#14060a;font-style:normal;font-weight:800}
.card b{display:block;color:#fff;margin:.9rem 0 .3rem;font-size:1.1rem}.card span{color:#9da8c8;font-size:.86rem}
[data-testid="stMetric"]{background:linear-gradient(135deg,#ffffff12,#ffffff03);border:1px solid #ffffff1a;border-radius:18px;padding:1.1rem 1.3rem;box-shadow:inset 0 3px #ffb020}
[data-testid="stMetricValue"]{font-family:'Space Grotesk';color:#ffd48a}
.stButton button{border:0;border-radius:14px;padding:.6rem 1.6rem;font-weight:700;background:linear-gradient(135deg,#ffb020,#ff5a52);color:#190a05;box-shadow:0 8px 22px #ff7a1840;transition:.2s}
.stButton button p{font-weight:700}
.stButton button:hover{transform:translateY(-2px);filter:brightness(1.1);color:#190a05}
[data-testid="stFileUploaderDropzone"]{border:2px dashed #ffb02066;border-radius:20px;background:#ffb02008;padding:1.6rem}
[data-testid="stExpander"] details,[data-testid="stTable"],[data-testid="stVegaLiteChart"],[data-testid="stCode"]{border-radius:16px;background:#ffffff08}
[data-testid="stAlertContainer"]{border-radius:16px;border:1px solid #ffffff1f}
[data-testid="stImage"] img{border-radius:18px;border:1px solid #ffffff2b;box-shadow:0 18px 40px #0008}
.intro{position:fixed;inset:0;z-index:1000000;background:radial-gradient(600px at 50% 40%,#1b2752,#05070f);display:flex;flex-direction:column;align-items:center;justify-content:center;animation:bye .7s ease 3.2s forwards}
.intro svg{width:170px;height:170px}
.intro .ring{stroke-dasharray:600;stroke-dashoffset:600;animation:draw 1.4s ease forwards}
.intro .in{opacity:0;animation:rise .7s ease 1s forwards}
.intro .name{font-size:clamp(1.6rem,4vw,2.8rem);font-weight:700;color:#fff;letter-spacing:.16em;margin-top:1.2rem;text-align:center;opacity:0;animation:rise .8s ease 1.3s forwards}
.intro .sub{color:#aeb8d6;opacity:0;text-align:center;animation:rise .8s ease 1.7s forwards}
.intro .bar{width:240px;height:4px;border-radius:4px;background:#ffffff18;margin-top:1.6rem;overflow:hidden}
.intro .bar div{height:100%;background:linear-gradient(90deg,#ffb020,#ff4d5e);animation:fill 3s ease forwards}
@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes float{50%{transform:translateY(-10px)}}
@keyframes road{to{background-position:62px 0}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes fill{from{width:0}to{width:100%}}
@keyframes bye{to{opacity:0;visibility:hidden}}
@media(max-width:900px){.signs{display:none}.hero{padding:1.8rem}}
</style>"""

SIGNS = """<div class="signs"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" fill="#fff" stroke="#e11d2e" stroke-width="11"/><text x="50" y="62" text-anchor="middle" font-size="34" font-weight="800" fill="#111">50</text></svg><svg viewBox="0 0 100 100"><polygon points="50,8 94,86 6,86" fill="#fff" stroke="#e11d2e" stroke-width="9" stroke-linejoin="round"/><rect x="46" y="36" width="8" height="26" rx="3" fill="#111"/><circle cx="50" cy="73" r="5" fill="#111"/></svg><svg viewBox="0 0 100 100"><polygon points="30,5 70,5 95,30 95,70 70,95 30,95 5,70 5,30" fill="#e11d2e" stroke="#fff" stroke-width="4"/><text x="50" y="61" text-anchor="middle" font-size="26" font-weight="800" fill="#fff">STOP</text></svg></div>"""

INTRO = """<div class="intro"><svg viewBox="0 0 200 200"><circle class="ring" cx="100" cy="100" r="88" fill="none" stroke="#ffb020" stroke-width="10"/><g class="in"><rect x="76" y="48" width="48" height="104" rx="24" fill="#16171f" stroke="#555a6b"/><circle cx="100" cy="72" r="12" fill="#ff3b4e"/><circle cx="100" cy="100" r="12" fill="#ffd166"/><circle cx="100" cy="128" r="12" fill="#2ee59d"/></g></svg><div class="name">TRUST LAB</div><div class="sub">Traffic Sign Recognition that knows when not to guess</div><div class="bar"><div></div></div></div>"""


def style():
    st.markdown(CSS, unsafe_allow_html=True)


def banner(title, subtitle):
    st.markdown(
        f'<div class="hero"><div><div class="tag">TRUST LAB</div><div class="title">{title}</div>'
        f"<p>{subtitle}</p></div>{SIGNS}</div>",
        unsafe_allow_html=True,
    )


def intro():
    """Animated opening screen, once per browser session."""
    if not st.session_state.get("intro_done"):
        st.session_state["intro_done"] = True
        st.markdown(INTRO, unsafe_allow_html=True)


def cards(items):
    html = "".join(f'<div class="card"><i>{a}</i><b>{b}</b><span>{c}</span></div>' for a, b, c in items)
    st.markdown(f'<div class="cards">{html}</div>', unsafe_allow_html=True)
