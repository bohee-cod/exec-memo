import streamlit as st

st.set_page_config(page_title="Management Brief", page_icon="▪", layout="wide")


def html(markup: str):
    st.markdown(" ".join(l.strip() for l in markup.splitlines() if l.strip()), unsafe_allow_html=True)


# ─────────────────────────────────────────────── style
html("""<style>
@import url("https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css");
:root{--nv:#0B1F3A;--nv2:#16305A;--ink:#0E1726;--sub:#3E4A5C;--mut:#7A8597;--rule:#DCE2EA;--bg:#F1F4F8;
--acc:#2457F5;--accs:#E8EEFF;--red:#E03131;--reds:#FFECEC;--blue:#1C63E8;--blues:#E7F0FF;--amb:#E8890C;--ambs:#FFF4E0;--ok:#0E9F6E;--oks:#E3F7EF;--yl:#FFD43B}
html,body,.stApp,.stMarkdown,button,input{font-family:Pretendard,"Pretendard Variable",system-ui,sans-serif !important}
.stApp{background:var(--bg)}
.block-container{max-width:1180px;padding:0 1.6rem 4rem}
header[data-testid="stHeader"],#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"]{display:none !important}
.stMarkdown p{margin:0}
.b{word-break:keep-all;overflow-wrap:break-word}
.nw{white-space:nowrap}
/* masthead : full-width navy band */
.block-container>div{gap:0}
.mh{display:flex;justify-content:space-between;align-items:flex-end;gap:1rem;flex-wrap:wrap;background:var(--nv);color:#fff;
padding:2.2rem 0 1.7rem;box-shadow:0 0 0 100vmax var(--nv);clip-path:inset(0 -100vmax);margin-bottom:1.2rem}
.mh .k{font-size:.78rem;font-weight:800;letter-spacing:.08em;color:var(--yl)}
.mh .xh1{font-size:2.2rem;font-weight:800;letter-spacing:-.03em;margin:.3rem 0 0;line-height:1.15;color:#fff}
.mh .d{font-size:.88rem;color:#C9D4E6;text-align:right;line-height:1.6}
.mh .d b{color:#fff}
/* tabs : pills */
.stTabs [role="tablist"],.stTabs [data-baseweb="tab-list"]{gap:.5rem;border-bottom:0 !important;margin-bottom:.6rem}
.stTabs [data-testid="stTab"],.stTabs [data-baseweb="tab"]{min-height:46px;height:46px;padding:0 1.3rem;border-radius:999px;background:#fff;border:1.5px solid var(--rule)}
.stTabs [data-testid="stTab"] p,.stTabs [data-baseweb="tab"] p{font-size:.98rem !important;font-weight:800 !important;color:var(--sub)}
.stTabs [data-testid="stTab"][aria-selected="true"],.stTabs [data-baseweb="tab"][aria-selected="true"]{background:var(--nv);border-color:var(--nv)}
.stTabs [aria-selected="true"] p{color:#fff !important}
.stTabs .react-aria-SelectionIndicator,.stTabs [data-baseweb="tab-highlight"],.stTabs [data-baseweb="tab-border"]{display:none !important}
/* verdict */
.vd{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:1rem;margin:1rem 0 1rem}
.vd>div{border-radius:16px;padding:1.6rem 1.8rem}
.vd .l{background:#fff;border:2px solid var(--red);box-shadow:0 10px 30px -18px rgba(224,49,49,.55)}
.vd .l.g{border-color:var(--ok);box-shadow:0 10px 30px -18px rgba(14,159,110,.55)}
.vd .r{background:var(--nv);color:#fff}
.vd .tg{display:inline-flex;align-items:center;gap:.35rem;font-size:.78rem;font-weight:800;color:#fff;background:var(--red);padding:.3rem .7rem;border-radius:999px}
.vd .l.g .tg{background:var(--ok)}
.vd .tg i{display:none}
.vd .xh2{font-size:2.1rem;font-weight:900;letter-spacing:-.035em;line-height:1.22;margin:.75rem 0 .7rem;color:var(--red)}
.vd .l.g .xh2{color:var(--ok)}
.vd p{font-size:.98rem;color:var(--sub);line-height:1.7;word-break:keep-all;overflow-wrap:break-word}
.vd .lab{font-size:.8rem;font-weight:700;color:#AFC0DA}
.vd .big{font-size:2.7rem;font-weight:900;letter-spacing:-.03em;line-height:1.1;margin:.45rem 0 .3rem;font-variant-numeric:tabular-nums;color:var(--yl)}
.vd .big small{font-size:1rem;font-weight:700;color:#fff;margin-left:.3rem}
.vd .cmp{margin-top:.9rem;display:grid;gap:.45rem}
.vd .cmp div{display:flex;justify-content:space-between;gap:.8rem;font-size:.9rem;border-top:1px solid rgba(255,255,255,.14);padding-top:.45rem}
.vd .cmp span{color:#C9D4E6}.vd .cmp b{color:#fff;font-variant-numeric:tabular-nums;text-align:right}
@media(max-width:860px){.vd{grid-template-columns:1fr}}
/* figures */
.fg{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.7rem}
.fg>div{background:#fff;border-radius:14px;padding:1rem 1rem 1.1rem;border-top:5px solid var(--nv2);box-shadow:0 4px 14px -10px rgba(11,31,58,.35)}
.fg>div.tr{border-top-color:var(--red)}.fg>div.tb{border-top-color:var(--blue)}
.fg .l{font-size:.78rem;font-weight:700;color:var(--sub)}
.fg .v{font-size:1.9rem;font-weight:900;letter-spacing:-.03em;margin:.3rem 0 .25rem;font-variant-numeric:tabular-nums;color:var(--ink)}
.fg .v small{font-size:.82rem;font-weight:700;color:var(--mut);margin-left:.15rem}
.fg .v{white-space:nowrap}.fg .v.sm{font-size:1.4rem}
.fg .v.r{color:var(--red)}.fg .v.bl{color:var(--blue)}
.fg .s{font-size:.75rem;color:var(--mut);line-height:1.5;word-break:keep-all}
@media(max-width:1000px){.fg{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:560px){.fg{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* section head */
.sh{display:flex;align-items:center;justify-content:space-between;gap:1rem;margin:2.4rem 0 .9rem;flex-wrap:wrap}
.sh .xh3{display:flex;align-items:center;gap:.55rem;font-size:1.25rem;font-weight:900;letter-spacing:-.02em;margin:0;color:var(--ink)}
.sh .xh3::before{content:"";width:6px;height:1.15em;border-radius:3px;background:var(--acc)}
.sh span{font-size:.8rem;color:var(--mut);word-break:keep-all}
/* table */
.tb{width:100%;border-collapse:separate;border-spacing:0;font-size:.9rem;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 4px 14px -10px rgba(11,31,58,.35)}
.tb th{background:var(--nv);color:#fff;font-size:.8rem;font-weight:700;text-align:center;padding:.75rem .7rem;white-space:nowrap}
.tb td{padding:.72rem .7rem;border-bottom:1px solid var(--rule);text-align:right;font-variant-numeric:tabular-nums;color:var(--ink)}
.tb td.c{text-align:center;word-break:keep-all;font-weight:600}
.tb td.m{color:var(--sub);font-size:.82rem;text-align:center;word-break:keep-all}
.tb tr.hl td{background:#FFF8DB;font-weight:800}
.tb tr.sum td{font-weight:900;background:var(--accs);color:var(--acc);border-bottom:0}
/* bars */
.br{display:grid;gap:.85rem;background:#fff;border-radius:14px;padding:1.3rem 1.4rem;box-shadow:0 4px 14px -10px rgba(11,31,58,.35)}
.br .r{display:grid;grid-template-columns:10rem minmax(0,1fr) 7rem;gap:1rem;align-items:center;font-size:.9rem;font-weight:600}
.br .t{height:20px;background:var(--bg);position:relative;border-radius:6px;overflow:hidden}
.br .t i{position:absolute;top:0;bottom:0;border-radius:6px}
.br .r b{text-align:right;font-variant-numeric:tabular-nums;font-size:.98rem;font-weight:900}
@media(max-width:600px){.br .r{grid-template-columns:7rem minmax(0,1fr) 5rem;font-size:.8rem}}
.note{font-size:.8rem;color:var(--sub);margin-top:.6rem;word-break:keep-all}
/* risk */
.rk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.8rem}
@media(max-width:900px){.rk{grid-template-columns:1fr}}
.rk>div{background:#fff;border-radius:14px;padding:.4rem 1.1rem .6rem;box-shadow:0 4px 14px -10px rgba(11,31,58,.35)}
.rk .xh4{font-size:.9rem;font-weight:900;color:var(--nv);margin:.8rem 0 .2rem}
.rk .it{display:flex;gap:.8rem;align-items:flex-start;padding:.75rem 0;border-top:1px solid var(--rule)}
.rk .it div{flex:1;min-width:0}
.rk .it b{display:block;font-size:.92rem;color:var(--ink)}
.rk .it span{display:block;font-size:.8rem;color:var(--sub);margin-top:.15rem;line-height:1.5;word-break:keep-all}
.lv{flex:none;font-size:.74rem;font-weight:800;padding:.25rem .6rem;border-radius:999px;white-space:nowrap;margin-top:.05rem;font-style:normal;color:#fff}
.lv.risk{background:var(--red)}.lv.chk{background:var(--amb)}.lv.bad{background:var(--blue)}.lv.ok{background:var(--ok)}
/* steps */
.sp{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.8rem}
@media(max-width:900px){.sp{grid-template-columns:repeat(2,minmax(0,1fr))}}
.sp>div{background:#fff;border-radius:14px;padding:1.1rem 1.1rem 1.2rem;box-shadow:0 4px 14px -10px rgba(11,31,58,.35)}
.sp .n{display:inline-flex;width:32px;height:32px;border-radius:50%;align-items:center;justify-content:center;font-size:.9rem;font-weight:900;color:#fff;background:var(--acc)}
.sp b{display:block;font-size:1rem;margin:.65rem 0 .3rem;color:var(--ink)}
.sp span{font-size:.84rem;color:var(--sub);line-height:1.55;word-break:keep-all}
/* conclusion */
.cn{margin-top:2.4rem;background:linear-gradient(120deg,var(--nv) 0%,var(--nv2) 100%);color:#fff;padding:1.6rem 1.8rem;border-radius:16px}
.cn .k{display:inline-block;font-size:.78rem;font-weight:900;letter-spacing:.06em;color:var(--nv);background:var(--yl);padding:.25rem .7rem;border-radius:999px}
.cn ul{margin:.8rem 0 0;padding:0;list-style:none;display:grid;gap:.5rem}
.cn li{position:relative;padding-left:1.2rem;font-size:1rem;line-height:1.65;word-break:keep-all}
.cn li::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:8px;border-radius:50%;background:var(--yl)}
.cn b{color:var(--yl);font-weight:900}
/* sources */
.sc{display:grid;gap:.4rem}
.sc .g{display:inline-block;justify-self:start;font-size:.78rem;font-weight:800;color:var(--acc);background:var(--accs);padding:.25rem .7rem;border-radius:999px;margin:.9rem 0 .3rem}
.sc a{display:grid;grid-template-columns:minmax(0,13rem) minmax(0,1fr) auto;gap:1rem;align-items:center;padding:.85rem 1.1rem;background:#fff;border-radius:12px;border:1.5px solid transparent;text-decoration:none !important;color:var(--ink) !important;box-shadow:0 4px 14px -12px rgba(11,31,58,.35);transition:all .15s}
.sc a:hover{border-color:var(--acc);transform:translateY(-1px)}
.sc a b{font-size:.92rem}
.sc a span{font-size:.84rem;color:var(--sub);word-break:keep-all}
.sc a em{font-style:normal;font-size:.8rem;font-weight:800;color:#fff;background:var(--acc);padding:.35rem .85rem;border-radius:999px;white-space:nowrap}
@media(max-width:700px){.sc a{grid-template-columns:1fr auto}.sc a span{grid-column:1/-1;grid-row:2}}
.gap{height:2.4rem}
.stButton button[kind="primary"]{background:var(--nv) !important;border-color:var(--nv) !important;color:#fff !important;font-weight:800}
.stTextInput input{border-radius:8px}
</style>""")

# ─────────────────────────────────────────────── password (Secrets PASSWORD)
try:
    _PW = str(st.secrets.get("PASSWORD", ""))
except Exception:
    _PW = ""
if _PW and not st.session_state.get("ok"):
    c = st.columns([1, 1.1, 1])[1]
    with c:
        html('<div style="height:16vh"></div><div class="mh" style="box-shadow:none;clip-path:none;border-radius:16px;padding:1.6rem 1.6rem">'
             '<div><div class="k">MANAGEMENT BRIEF</div><div class="xh1" style="font-size:1.6rem">경영 이슈 브리프</div></div></div>'
             '<div style="height:1rem"></div>')
        pw = st.text_input("비밀번호", type="password", placeholder="비밀번호")
        if st.button("열기", use_container_width=True, type="primary"):
            if pw == _PW:
                st.session_state["ok"] = True
                st.rerun()
            else:
                st.error("비밀번호가 맞지 않습니다.")
    st.stop()


# ─────────────────────────────────────────────── helpers
def verdict(tag, title, desc, lab, big, unit, rows, tone="r"):
    cmp = "".join(f'<div><span>{a}</span><b>{b}</b></div>' for a, b in rows)
    html(f'<div class="vd"><div class="l {"g" if tone == "g" else ""}"><div class="tg"><i></i>{tag}</div>'
         f'<div class="xh2 b">{title}</div><p class="b">{desc}</p></div>'
         f'<div class="r"><div class="lab">{lab}</div><div class="big">{big}<small>{unit}</small></div>'
         f'<div class="cmp">{cmp}</div></div></div>')


def figures(items):
    cls = {"r": " r", "b": " bl"}
    html('<div class="fg">' + "".join(
        f'<div class="{"tr" if c == "r" else "tb" if c == "b" else ""}"><div class="l">{l}</div><div class="v{cls.get(c, "")}{" sm" if len(v) > 7 else ""}">{v}<small>{u}</small></div><div class="s">{s}</div></div>'
        for l, v, u, s, c in items) + '</div>')


def head(title, note=""):
    html(f'<div class="sh"><div class="xh3">{title}</div><span>{note}</span></div>')


def table(cols, rows, kinds, hl=(), sum_row=None):
    th = "".join(f"<th>{c}</th>" for c in cols)
    body = ""
    for i, r in enumerate(rows):
        tds = "".join(f'<td class="{k}">{v}</td>' for v, k in zip(r, kinds))
        body += f'<tr{" class=hl" if i in hl else ""}>{tds}</tr>'
    if sum_row:
        body += '<tr class="sum">' + "".join(f'<td class="{k}">{v}</td>' for v, k in zip(sum_row, kinds)) + '</tr>'
    html(f'<table class="tb"><tr>{th}</tr>{body}</table>')


def bars(items, mx):
    out = ""
    for n, a, b, col in items:
        if a == b:
            t = f'<i style="left:0;width:{a / mx * 100:.1f}%;background:{col}"></i>'
            lab = f"{a:g}"
        else:
            m = (a + b) / 2   # 범위의 중간값으로 막대 하나
            t = f'<i style="left:0;width:{m / mx * 100:.1f}%;background:{col}"></i>'
            lab = f"{a:g}~{b:g}"
        out += f'<div class="r"><span>{n}</span><div class="t">{t}</div><b>{lab}억</b></div>'
    html(f'<div class="br">{out}</div>')


LV = {"위험": "risk", "확인 필요": "chk", "부정적": "bad", "양호": "ok", "사전 확인 필수": "risk"}


def risks(groups):
    cols = ""
    for g, items in groups:
        its = "".join(f'<div class="it"><div><b>{n}</b><span>{d}</span></div><em class="lv {LV[l]}">{l}</em></div>'
                      for n, d, l in items)
        cols += f'<div><div class="xh4">{g}</div>{its}</div>'
    html(f'<div class="rk">{cols}</div>')


def steps(items):
    html('<div class="sp">' + "".join(
        f'<div><span class="n">{i + 1}</span><b>{t}</b><span>{d}</span></div>' for i, (t, d) in enumerate(items)) + '</div>')


def conclusion(lines):
    html('<div class="cn"><div class="k">CONCLUSION</div><ul>' + "".join(f"<li>{l}</li>" for l in lines) + '</ul></div>')


def sources(groups):
    out = ""
    for g, items in groups:
        out += f'<div class="g">{g}</div>' + "".join(
            f'<a href="{u}" target="_blank" rel="noopener"><b>{n}</b><span>{d}</span><em>원문 보기 →</em></a>'
            for n, d, u in items)
    html(f'<div class="sc">{out}</div>')


# ─────────────────────────────────────────────── masthead
html('<div class="mh"><div><div class="k">MANAGEMENT BRIEF</div><div class="xh1">경영 이슈 브리프</div></div>'
     '<div class="d"><b>2026.12.18</b> 기준<br>검토 안건 <b>3건</b></div></div>')

t1, t2, t3 = st.tabs(["① 건강식품 D2C 지분 인수", "② 명동 매물 · 팝업 비용", "③ 일본 팝업 비용"])

# ═══════════════════════════════════════════════ ① 인수 검토
with t1:
    verdict("결론", "투자가치 불분명,<br>실사 전 결정 보류",
            "매도 측은 지분 50%를 최대 10억에 제안했습니다. 숫자가 검증되지 않았고 수익성이 흔들리고 있어, "
            "지금 조건으로 판단하기 어렵습니다.",
            "50% 지분 · 매도 측 제시", "최대 10", "억",
            [("1월 무조건 납입", "5억"), ("실적 달성 시 추가", "4월 3억 · 7월 2억"), ("당사 추정 가치", "2.5~5억")])
    figures([
        ("6~11월 누적 매출", "41.9", "억", "VAT 포함 · 런칭 6개월", ""),
        ("월매출 고점 대비", "−48", "%", "6월 9.3억 → 11월 4.9억", "b"),
        ("공헌이익률", "9.4", "%", "6월 47% → 11월 · 12월(1~16일) 약 22%", "b"),
        ("광고 효율 ROAS", "146", "%", "평균 196% → 12월 예상 · 손익분기 약 137%", "b"),
        ("광고비 비중", "55~63", "%", "매출 대비 · 효율 하락 시 바로 적자", "r"),
        ("단일 브랜드 의존", "96.4", "%", "남성활력 · 누적 매출 기준", "r"),
    ])

    head("매도 측 제안", "12.17 수신 · 연환산 영업이익 20억 × PER 1배 → 50% 10억")
    a, b = st.columns([1.25, 1], gap="large")
    with a:
        table(["구분", "매도 측 숫자", "당사 확인"], [
            ("2026.6~12 예상", "매출 52억 · 영업이익 10억", "IR 안에서도 49.6억(4·14p)과 48.9억(16·17p)으로 서로 다름"),
            ("12.1~16 실적", "매출 4.8억 · 공헌이익 1.06억", "보름치 · 11월 대비 급증 이유 확인"),
            ("연환산", "매출 100억 · 영업이익 20억", "7개월 단순 연환산 시 89억 · 17억"),
            ("2027 예상", "매출 150억 · 영업이익 30억", "IR에서 150억은 2028년 전망 · IR 2027은 100억 · 10억"),
            ("기타 제시", "전자담배 판매 협업 · 1월 헤어케어 런칭", "광고 규제 · 자금 사용처 검증 필요"),
        ], ["c", "c", "m"])
    with b:
        table(["납입", "금액", "조건", "누적"], [
            ("2027.1월", "5억", "조건 없음", "5억"),
            ("2027.4월", "3억", "1분기 매출 25억 · 영업이익 5억", "8억"),
            ("2027.7월", "2억", "2분기 매출 35억 · 영업이익 7억", "10억"),
        ], ["c", "", "c", ""], hl=(0,))
        html('<div class="note">목표 미달 시 추가 납입 의무 없음 · 첫 5억은 실사 없이 납입되는 구조</div>')

    head("50% 지분 가격 비교", "억원 · 범위는 중간값으로 막대 표시 · 당사 추정은 정상화 영업이익 2~4억 × 2~3배")
    bars([("매도 측 제시", 10, 10, "#E03131"), ("첫 납입 (무조건)", 5, 5, "#E8890C"), ("당사 추정", 2.5, 5, "#2457F5")], 11)

    head("리스크", "빨강 위험 · 주황 확인 필요 · 파랑 부정적 추세")
    risks([
        ("숫자 신뢰성", [
            ("재무자료", "외부감사 없음 · 자체 작성 요약손익만", "위험"),
            ("계획 변경", "IR의 2028년 매출 150억이 제안서에서 2027년 숫자로 바뀜 · 이익 10억 → 30억", "위험"),
            ("자료 내 불일치", "2026년 매출이 52억(제안) · 49.6억(IR 4·14p) · 48.9억(IR 16·17p)으로 제각각", "위험"),
            ("연환산 근거", "12월 보름치 추세 가정 · 7개월 기준 89억·17억", "확인 필요"),
        ]),
        ("수익성 · 사업", [
            ("매출 추이", "월매출 고점 대비 48% 감소", "부정적"),
            ("공헌이익률", "47% → 9.4% (12월 일부 회복)", "부정적"),
            ("의존도", "광고비 55~63% · 단일 브랜드 96% · 운영 6개월", "위험"),
        ]),
        ("구조 · 법률", [
            ("첫 납입", "1월 5억을 실사 없이 무조건 납입", "위험"),
            ("경영권", "50%는 과반 아님 · 운영 통제 어려움", "위험"),
            ("광고 규제", "건기식 미인정 제품 효능 광고 (식품표시광고법)", "확인 필요"),
        ]),
    ])

    head("진행한다면 먼저 할 일", "1월 납입 전")
    steps([("간이 실사", "부가세 신고서 · PG 정산 · 광고 계정 · 부채"),
           ("달성 기준 명확화", "매출 VAT 제외 · 광고비 발생주의 · 당사 확인"),
           ("납입 방식 확인", "신주 증자인지 구주 매입인지"),
           ("주주간 계약", "동의권 · 재무자료 열람권 · 잔여 지분 옵션")])

    conclusion([
        "숫자 신뢰성 · 수익성 하락 · 광고와 단일 브랜드 의존 · 법적 리스크로 <b>현재 투자가치가 불분명</b>합니다.",
        "같은 IR 안에서도 2026년 매출이 49.6억과 48.9억으로 다르고, 제안서의 2027년 150억은 <b>IR의 2028년 전망치</b>입니다.",
        "지금 조건으로 결정하기보다 <b class='nw'>1월 납입 전 실사</b>로 숫자를 먼저 확인해야 합니다.",
        "진행한다면 <span class='nw'>달성 기준 명확화</span>와 <b class='nw'>주주간 계약</b>이 필수입니다.",
    ])
    html('<div class="gap"></div>')

# ═══════════════════════════════════════════════ ② 명동 매물 · 팝업
with t2:
    verdict("결론", "매물은 보류,<br>팝업으로 먼저 검증",
            "충무로1가 22-10 매물은 월세가 낮지만 권리금 6억 부담이 크고, 담배소매인 지정과 권리금 회수가 불확실합니다.",
            "팝업 2주 예상 비용 · 15~30평", "3,700~8,700", "만원",
            [("임대", "1,000~3,000만"), ("집기 · 인테리어", "1,500~3,500만"), ("인력", "700~1,200만")], tone="g")
    figures([
        ("매물 월세", "1,800~2,000", "만", "하루 60~67만 · 팝업 대관가보다 낮음", ""),
        ("권리금", "6", "억", "1층 평당 약 3,529만 · 조율 불가 입장", "r"),
        ("초기 투입자금", "8", "억", "권리금 6억 + 보증금 2억", "r"),
        ("매장 연 실질 부담", "3.7~3.9", "억", "권리금 미회수 · 기회비용 포함", "r"),
        ("팝업 연 3회", "1.2~2.1", "억", "회당 2주 · 임대·집기·인력 포함", ""),
        ("소매인 거리 제한", "100", "m", "인근 위베이프 · 지정 가능 여부 미확인", "r"),
    ])

    head("팝업 예상 비용", "15~30평 · 브랜드 연출형 · 만원 · VAT 별도")
    a, b = st.columns([1.1, 1], gap="large")
    with a:
        table(["구분", "1주", "2주", "1개월"], [
            ("임대료", "600~1,500", "1,000~3,000", "2,000~5,000"),
            ("인테리어 · 집기", "1,500~3,500", "1,500~3,500", "2,000~4,000"),
            ("운영 인력 (3~4명)", "300~600", "700~1,200", "1,200~2,000"),
            ("기타 (기획·철거·마케팅)", "300~700", "500~1,000", "700~1,500"),
        ], ["c", "", "", ""], sum_row=("합계", "2,700~6,300", "3,700~8,700", "5,900~12,500"))
    with b:
        table(["상권", "규모", "임대 시세"], [
            ("성수 핵심 (연무장길)", "50평", "일 약 1,000만"),
            ("성수 이면도로", "50평", "일 200~300만"),
            ("성수 소형 (2024)", "10~20평대", "주 500~1,600만"),
            ("성수 최고가", "대형", "일 최대 2,500만"),
            ("명동 메인거리", "1층 4평", "일 25만~"),
            ("명동 메인 초입", "3층 30평", "일 50만~"),
            ("명동/남산", "1층 100평", "일 500만~"),
            ("명동 15~30평 (환산)", "1층", "일 약 80~200만"),
        ], ["c", "c", ""], hl=(7,))
        html('<div class="note">명동은 팝업 대관 플랫폼 평일 시작가 · 주말 할증 · 수수료 10% 별도</div>')

    head("매장 vs 팝업 · 연간 비용", "억원 · 막대 길이 = 예상 범위의 중간값 · 매장은 임대 관련만 (인력·인테리어 별도)")
    bars([("매장 · 권리금 미회수", 3.68, 3.92, "#E03131"), ("매장 · 50% 회수", 3.08, 3.32, "#E8890C"),
          ("매장 · 전액 회수", 2.48, 2.72, "#E8890C"), ("팝업 연 4회", 1.6, 2.8, "#2457F5"),
          ("팝업 연 3회", 1.2, 2.1, "#2457F5"), ("팝업 연 1회", 0.4, 0.9, "#2457F5")], 4.2)
    html('<div class="note">매장은 월세 + 권리금 5년 배분 + 기회비용(8억 × 4%) · 매장은 연중 운영, 팝업 연 3회는 42일 운영</div>')

    head("매물 검토", "빨강 위험 · 주황 확인 필요 · 파랑 부정적 · 초록 양호")
    risks([
        ("매물 조건", [
            ("월세", "1,800~2,000만 · 주변 대비 저렴", "양호"),
            ("입지", "명동 메인 · 유니클로 앞 · 외국인 유동", "양호"),
            ("권리금", "6억 · 6개월 미계약 · 약국 5.5억 제안 거절", "위험"),
        ]),
        ("공간 활용", [
            ("지하 11평", "경사 높고 입구 좁아 창고 활용 어려움", "부정적"),
            ("간판 · 파사드", "노출 영역이 작음", "부정적"),
            ("실사용 면적", "사실상 1층 17평", "확인 필요"),
        ]),
        ("규제 · 회수", [
            ("담배소매인 지정", "서울 100m 기준 · 인근 전자담배 매장", "사전 확인 필수"),
            ("기존 업소 특례", "거리 제한 2년 유예 업소 포함 여부", "확인 필요"),
            ("권리금 회수", "퇴점 시 회수 여부 불확실", "위험"),
        ]),
    ])

    head("계약 검토 전 확인 순서", "장기 매장을 검토할 경우")
    steps([("제조사 실제 지원 내역", "타사 팝업 장소 · 평수 · 기간 · 지원금액"),
           ("소매인 지정 사전 확인", "중구청 거리 기준 · 특례 업소 포함 여부"),
           ("권리금 인하 협상", "6개월 공실 · 5.5억 거절 → 협상 여지"),
           ("계약 특약", "지정 불가 시 해제 · 반환 (임대인 · 양도인 모두)")])

    conclusion([
        "권리금 6억을 지급하면서까지 서둘러 계약할 필요성은 낮습니다.",
        "<b class='nw'>제조사 지원 팝업</b>으로 <b class='nw'>매출과 상권을 먼저 검증</b>하는 것이 좋습니다.",
        "장기 매장을 검토한다면 <span class='nw'>소매인 지정 확인</span> · <span class='nw'>권리금 인하</span> · <span class='nw'>반환 특약</span>이 먼저입니다.",
    ])

    head("출처", "행을 누르면 원문이 새 창으로 열립니다")
    sources([
        ("성수 임대 시세", [
            ("뉴스토마토", "성수 핵심 50평 일 1,000만 · 이면 일 200~300만 · 주 3,000~5,000만", "https://www.newstomato.com/readnews.aspx?no=1235144"),
            ("경향신문", "성수 소형 주 500~1,600만 · 권리금 평당 2,000~3,000만", "https://www.khan.co.kr/article/202403030700001"),
            ("한경", "성수 하루 임대료 최대 2,500만", "https://landvalueup.hankyung.com/?p=13649"),
        ]),
        ("명동 대관가", [
            ("팝업코리아 · 명동 4평", "명동 메인거리 1층 4평 · 평일 일 25만~", "https://popupkorea.co.kr/space/463"),
            ("팝업코리아 · 명동 30평", "명동 메인 3층 30평 · 평일 일 50만~", "https://www.popupkorea.co.kr/space/824"),
            ("팝업코리아 · 명동/남산 100평", "1층 100평 · 평일 일 500만~", "https://www.popupkorea.co.kr/space/648"),
        ]),
        ("예산 · 집기", [
            ("위픽", "항목별 예산 비중 · 인테리어 40~45%", "https://letter.wepick.kr/post/24326"),
            ("크몽", "10평 이상 팝업 세팅 · 철수 패키지 800만", "https://kmong.com/gig/773375"),
        ]),
        ("담배소매인 규제", [
            ("서울시", "담배소매인 지정거리 100m 이상", "https://news.seoul.go.kr/economy/archives/500839"),
            ("경기일보", "기존 합성니코틴 업소 거리 제한 2년 유예 특례", "https://www.kyeonggi.com/article/20260330580455"),
        ]),
    ])
    html('<div class="gap"></div>')

# ═══════════════════════════════════════════════ ③ 일본 팝업 비용
JP_CSS = """<style>
.jp2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem;margin:.2rem 0 0}
@media(max-width:900px){.jp2{grid-template-columns:1fr}}
.jp2>div{background:#fff;border-radius:18px;padding:1.5rem 1.6rem 1.3rem;box-shadow:0 10px 30px -18px rgba(11,31,58,.45);border-top:6px solid var(--c)}
.jp2 .hd{display:flex;justify-content:space-between;align-items:flex-start;gap:.8rem}
.jp2 .nm{font-size:1.25rem;font-weight:900;color:#0E1726;letter-spacing:-.02em}
.jp2 .pd{font-size:.82rem;color:#7A8597;margin-top:.2rem}
.jp2 .st{font-size:.75rem;font-weight:800;color:#fff;background:var(--c);padding:.28rem .7rem;border-radius:999px;white-space:nowrap}
.jp2 .big{font-size:2.9rem;font-weight:900;letter-spacing:-.04em;color:#0E1726;margin:.7rem 0 .1rem;font-variant-numeric:tabular-nums;line-height:1.1}
.jp2 .big small{font-size:1.05rem;font-weight:700;color:#7A8597;margin-left:.2rem}
.jp2 .sub{display:flex;flex-wrap:wrap;gap:.4rem .9rem;font-size:.86rem;color:#3E4A5C;word-break:keep-all}
.jp2 .sub b{color:#0E1726}
.jp2 .sub .up{color:#0E9F6E;font-weight:800}
.jp2 .bar{display:flex;height:16px;border-radius:8px;overflow:hidden;background:#F1F4F8;margin:1rem 0 .9rem}
.jp2 .bar i{display:block;height:100%}
.jp2 .lg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.55rem .9rem}
.jp2 .lg div{display:flex;align-items:center;gap:.4rem;font-size:.82rem;color:#3E4A5C;min-width:0}
.jp2 .lg i{flex:none;width:10px;height:10px;border-radius:3px}
.jp2 .lg span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.jp2 .lg b{margin-left:auto;font-variant-numeric:tabular-nums;color:#0E1726;white-space:nowrap}
.jp2 .lg b.p{color:#7A8597;font-weight:600}
.jpc{background:#fff;border-radius:16px;padding:1.2rem 1.4rem;box-shadow:0 4px 14px -10px rgba(11,31,58,.35)}
.jpc .lgd{display:flex;gap:1.1rem;font-size:.8rem;color:#3E4A5C;margin-bottom:.8rem}
.jpc .lgd i{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:.35rem}
.jpc .r{display:grid;grid-template-columns:8rem minmax(0,1fr);gap:.9rem;align-items:center;padding:.5rem 0;border-top:1px solid #EEF1F5}
.jpc .r:first-of-type{border-top:0}
.jpc .r>span{font-size:.88rem;font-weight:700;color:#0E1726;word-break:keep-all}
.jpc .bb{display:grid;gap:.3rem}
.jpc .ln{display:grid;grid-template-columns:minmax(0,1fr) 5.2rem;gap:.6rem;align-items:center}
.jpc .t{height:11px;background:#F1F4F8;border-radius:6px;overflow:hidden}
.jpc .t i{display:block;height:100%;border-radius:6px}
.jpc .ln b{font-size:.84rem;text-align:right;font-variant-numeric:tabular-nums;color:#0E1726;white-space:nowrap}
.jpc .ln b.p{color:#7A8597;font-weight:600}
.jpk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.8rem}
@media(max-width:900px){.jpk{grid-template-columns:1fr}}
.jpk>div{background:#fff;border-radius:14px;padding:1rem 1.1rem;box-shadow:0 4px 14px -10px rgba(11,31,58,.35);border-left:5px solid var(--c)}
.jpk b{display:block;font-size:.95rem;color:#0E1726;margin-bottom:.3rem;word-break:keep-all}
.jpk span{font-size:.84rem;color:#3E4A5C;line-height:1.55;word-break:keep-all}
</style>"""

JP_CAT = [("임대", "#0B1F3A"), ("집기·운송", "#2457F5"), ("현지 인력", "#0E9F6E"),
          ("한국 출장", "#E8890C"), ("홍보", "#D6336C"), ("기타", "#98A2B3")]
JP_POP = [  # 이름, 기간, 상태, 색, 금액(만원, None=정산 전), 하루비용, 부가설명
    ("시부야 팝업 1차", "10/12~10/18 · 7일 · 곤도라", "확정", "#0B1F3A",
     [335.5, 742.7, 134.8, 231.7, 302.6, 12.9], "251만",
     '오브제 680만 포함 · 매출 <b>1.64억</b> · 매출 대비 <span class="up">10.7%</span>'),
    ("신오쿠보 팝업", "12/14~12/20 · 7일 · 니레업스", "진행 중", "#E8890C",
     [917.1, 285.7, None, 676.9, 0, 30.3], "273만",
     '현지 인력비 · 매출은 <b>종료 후 반영</b>'),
]


def _jp_cards():
    out = ""
    for nm, pd, stt, c, v, day, sub in JP_POP:
        tot = sum(x or 0 for x in v)
        bar = "".join(f'<i style="width:{(x or 0) / tot * 100:.2f}%;background:{cc}"></i>'
                      for x, (_, cc) in zip(v, JP_CAT) if x)
        lg = "".join(f'<div><i style="background:{cc}"></i><span>{n}</span>'
                     + (f'<b>{x:,.0f}만</b>' if x else f'<b class="p">{"정산 전" if x is None else "·"}</b>') + '</div>'
                     for x, (n, cc) in zip(v, JP_CAT))
        out += (f'<div style="--c:{c}"><div class="hd"><div><div class="nm">{nm}</div><div class="pd">{pd}</div></div>'
                f'<span class="st">{stt}</span></div><div class="big">{tot:,.0f}<small>만원</small></div>'
                f'<div class="sub"><span>하루 약 <b>{day}</b></span><span>{sub}</span></div>'
                f'<div class="bar">{bar}</div><div class="lg">{lg}</div></div>')
    return f'<div class="jp2">{out}</div>'


def _jp_compare():
    mx = max(max(x or 0 for x in p[4]) for p in JP_POP)
    rows = ""
    for i, (n, _) in enumerate(JP_CAT):
        lns = ""
        for p in JP_POP:
            x = p[4][i]
            w = (x or 0) / mx * 100
            lab = f'<b>{x:,.0f}만</b>' if x else f'<b class="p">{"정산 전" if x is None else "·"}</b>'
            lns += f'<div class="ln"><div class="t"><i style="width:{w:.1f}%;background:{p[3]}"></i></div>{lab}</div>'
        rows += f'<div class="r"><span>{n}</span><div class="bb">{lns}</div></div>'
    lgd = "".join(f'<span><i style="background:{p[3]}"></i>{p[0]}</span>' for p in JP_POP)
    return f'<div class="jpc"><div class="lgd">{lgd}</div>{rows}</div>'


JP_KEY = [
    ("#0B1F3A", "총액은 비슷, 구성은 다름", "시부야는 오브제 680만 · 신오쿠보는 대관료 917만(시부야의 2.7배)"),
    ("#E8890C", "한국 출장비가 가장 큰 변수", "시부야 232만(13%) · 신오쿠보 677만(35%) · 현지 인력으로 대체하면 절감"),
    ("#0E9F6E", "시부야는 비용 대비 효과 확인", "1,760만으로 7일 매출 1.64억 · 사은품 659만 · 카드수수료 393만 별도"),
]



with t3:
    html(JP_CSS)
    html(_jp_cards())
    html('<div style="height:.9rem"></div><div class="jpk">' + "".join(
        f'<div style="--c:{c}"><b>{t}</b><span>{d}</span></div>' for c, t, d in JP_KEY) + '</div>')
    html('<div class="note">만원 · 소비세 제외 · 한국 출장비 포함 · 신오쿠보는 12/11 구매분까지 반영 (시설이용료 선급금 포함) · 보증금 167만은 돌려받을 돈이라 제외 · 오브제 680만은 1차에 전액 반영 (이후 팝업·매장에서 재사용 가능성 있음)</div>')
    with st.expander("항목별 비교 · 상세 내역 · 확인 사항 보기"):
        html(_jp_compare())
        head("① 시부야 팝업 1차", "10/12~10/18 · 곤도라 대관 · 원")
        table(["구분", "내용", "금액"], [
            ("임대", "곤도라 행사장 대관료 ¥390,000", "3,355,248"),
            ("집기·비품", "아마존 집기 3건 · 쿠팡 비품 · 테이프 · 목장갑", "375,127"),
            ("집기·오브제", "오브제 주문 제작 (9/23 선금 50% · 10/7 잔금 50%)", "6,800,000"),
            ("집기 운송", "오가사와라 이치로 ¥30,000", "252,054"),
            ("인력 (현지)", "아르바이트 4명 · 일당 + 급여·경비정산", "1,347,584"),
            ("인력 (출장)", "10/8~10/14 항공 · 숙박 · 교통 · 이심 (4~5명)", "2,317,051"),
            ("홍보", "히카루 출연료·인센티브", "1,143,543"),
            ("홍보", "곤도라 광고매체 (포스터) ¥84,000", "722,669"),
            ("홍보", "영상 제작 (아카기 게이스케) ¥44,000", "346,459"),
            ("홍보", "간판·배너·팜플렛·메뉴판·포스터·출력", "599,877"),
            ("홍보", "증정품 구매 (10/1)", "213,218"),
            ("기타", "폐기물 · 대기순번(JUNBAN) · 샘플 · 송금수수료", "128,525"),
        ], ["c", "m", ""], sum_row=["합계", "", "17,601,355"])
        table(["참고", "내용", "금액"], [
            ("매출", "말론 재팬 시부야 팝업 1차", "163,784,299"),
            ("사은품 증정", "재고 출고 · 판매촉진비", "6,587,789"),
            ("카드결제 수수료", "Square ¥463,506", "3,930,608"),
        ], ["c", "m", ""])
        html('<div class="note">제외: 9/7 일본 출장 약 134만 (사전 답사 여부 확인 필요) · 말론바 스티커 31만 (일본 발송 대응용) · 홍민영 프리랜서 (상시 마케팅 용역)</div>')

        head("② 신오쿠보 팝업", "12/14~12/20 · 니레업스 대관 · 12/11 구매분까지 반영 · 원")
        table(["구분", "내용", "금액"], [
            ("임대", "시설이용료 ¥1,000,000 (선급금 · 12월 비용 대체 예정)", "8,337,300"),
            ("임대", "주선수수료 ¥100,000", "833,730"),
            ("집기·비품", "시트지 · 백릿 필름 · 점착 시트 · UV 출력", "285,609"),
            ("집기·비품", "스태프 유니폼 (후드집업 · 11/26 엠에스이노버)", "825,455"),
            ("집기·비품", "12/3~12/11 현장 운영 비품 · 페트배너 · 미러시트 · 포스터 · 인쇄물 (10건)", "1,524,909"),
            ("집기·비품", "12/8 현지 비품 ¥26,600 (환율 약 8.3 추정)", "220,780"),
            ("인력 (출장)", "12/13~12/21 4인 항공 · 숙소", "6,768,633"),
            ("인력 (현지)", "아르바이트 (현금 지급 · 수령확인서)", "정산 전"),
            ("기타", "대기관리 시스템 ¥35,000 · 송금수수료", "302,599"),
        ], ["c", "m", ""], sum_row=["현재까지 합계", "", "19,099,015"])
        table(["별도", "내용", "금액"], [
            ("보증금", "대관 보증금 ¥200,000 · 돌려받을 돈", "1,667,460"),
        ], ["c", "m", ""])

        head("확인 사항", "빨강 위험 · 주황 확인 필요")
        risks([
            ("시부야 1차", [
                ("9/7 출장 134만", "팝업 사전 답사면 포함 · 법인 업무면 제외", "확인 필요"),
                ("운영비 ¥13,200", "MALONE JAPAN 요약표에만 있고 원장에서 미확인", "확인 필요"),
            ]),
            ("신오쿠보", [
                ("시설이용료 ¥1,000,000", "원장 비용 미반영 · 12월 선급금 → 비용 대체", "위험"),
                ("현지 아르바이트", "수령확인서 합계와 원천소득세 반영", "확인 필요"),
            ]),
            ("공통", [
                ("한국 쪽 집기 제작", "한국에서 만들어 보낸 집기가 더 있는지 지출결의 확인", "확인 필요"),
                ("사은품·매출", "신오쿠보 종료 후 매출·사은품 출고 반영", "확인 필요"),
            ]),
        ])

        conclusion([
            "시부야 1차는 오브제 680만을 포함해 <b class='nw'>약 1,760만 원</b>으로 7일 동안 <b class='nw'>매출 1.64억</b>을 냈습니다.",
            "신오쿠보는 대관료가 시부야의 약 2.7배이고 출장 인원이 늘어 <b class='nw'>현재까지 약 1,910만 원</b>입니다.",
            "두 팝업 모두 <b>한국 직원 출장비</b>가 큰 비중을 차지합니다. 현지 인력을 늘리면 줄일 수 있습니다.",
            "제조사 회신은 <b>시부야 확정 금액</b>과 <b>신오쿠보 진행 중 금액</b>을 나눠서 전달하는 것이 좋습니다.",
        ])
