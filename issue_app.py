import streamlit as st

st.set_page_config(page_title="Management Brief", page_icon="▪", layout="wide")


def html(markup: str):
    st.markdown(" ".join(l.strip() for l in markup.splitlines() if l.strip()), unsafe_allow_html=True)


# ─────────────────────────────────────────────── style
html("""<style>
@import url("https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css");
:root{--ink:#111418;--sub:#4A5058;--mut:#8A9097;--rule:#E4E6E9;--soft:#F4F5F6;
--acc:#1F4E46;--accs:#E8F0EE;--red:#C8261B;--reds:#FBEDEB;--blue:#1E4FD6;--blues:#ECF1FD;--amb:#9A5B00;--ambs:#FBF3E4;--ok:#1C7A4B;--oks:#E7F5EE}
html,body,.stApp,.stMarkdown,button,input{font-family:Pretendard,"Pretendard Variable",system-ui,sans-serif !important}
.stApp{background:#FCFCFB}
.block-container{max-width:1160px;padding:2.4rem 1.6rem 4rem}
header[data-testid="stHeader"],#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"]{display:none !important}
.stMarkdown p{margin:0}
.b{word-break:keep-all;overflow-wrap:break-word;color:var(--ink)}
.nw{white-space:nowrap}
/* masthead */
.mh{display:flex;justify-content:space-between;align-items:flex-end;gap:1rem;border-bottom:3px solid var(--ink);padding-bottom:.9rem;flex-wrap:wrap}
.mh .k{font-size:.78rem;font-weight:700;letter-spacing:.06em;color:var(--acc)}
.mh .xh1{font-size:2.1rem;font-weight:800;letter-spacing:-.03em;margin:.25rem 0 0;line-height:1.15;color:var(--ink)}
.mh .d{font-size:.85rem;color:var(--sub);text-align:right;line-height:1.6}
/* tabs */
.stTabs [data-baseweb="tab-list"]{gap:1.8rem;border-bottom:1px solid var(--rule);margin-bottom:.4rem}
.stTabs [data-baseweb="tab"]{height:52px;padding:0;background:transparent}
.stTabs [data-baseweb="tab"] p{font-size:1rem !important;font-weight:700 !important;color:var(--mut)}
.stTabs [aria-selected="true"] p{color:var(--ink) !important}
.stTabs [data-baseweb="tab-highlight"]{background-color:var(--ink) !important;height:3px}
.stTabs .react-aria-SelectionIndicator{background-color:var(--ink) !important;height:3px !important}
.stTabs [role="tablist"]{gap:1.8rem;border-bottom:1px solid var(--rule)}
.stTabs [data-testid="stTab"]{padding:0 0 .2rem;min-height:50px}
.stTabs [data-testid="stTab"] p{font-size:1rem !important;font-weight:700 !important;color:var(--mut)}
.stTabs [data-testid="stTab"][aria-selected="true"] p{color:var(--ink) !important}
.stTabs [data-baseweb="tab"]:hover p{color:var(--ink)}
.stButton button[kind="primary"]{background:var(--ink) !important;border-color:var(--ink) !important;color:#fff !important}
.stTextInput input{border-radius:4px}
.stTabs [data-baseweb="tab-border"]{display:none}
/* verdict */
.vd{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);margin:1.6rem 0 0;border-top:1px solid var(--ink)}
.vd>div{padding:1.4rem 0 1.5rem}
.vd .l{padding-right:2rem;border-right:1px solid var(--rule)}
.vd .r{padding-left:2rem}
.vd .tg{display:inline-flex;align-items:center;gap:.4rem;font-size:.76rem;font-weight:700;color:var(--red)}
.vd .tg i{width:7px;height:7px;border-radius:50%;background:var(--red)}
.vd .tg.g{color:var(--acc)}.vd .tg.g i{background:var(--acc)}
.vd .xh2{font-size:2rem;font-weight:800;letter-spacing:-.03em;line-height:1.25;margin:.55rem 0 .7rem;color:var(--ink)}
.vd p{font-size:.95rem;color:var(--sub);line-height:1.7}
.vd .lab{font-size:.78rem;font-weight:700;color:var(--mut)}
.vd .big{font-size:2.6rem;font-weight:800;letter-spacing:-.03em;line-height:1.1;margin:.4rem 0 .2rem;font-variant-numeric:tabular-nums}
.vd .big small{font-size:1rem;font-weight:700;color:var(--sub);margin-left:.25rem}
.vd .cmp{margin-top:.9rem;display:grid;gap:.35rem}
.vd .cmp div{display:flex;justify-content:space-between;font-size:.88rem;border-top:1px dashed var(--rule);padding-top:.35rem}
.vd .cmp span{color:var(--sub)}.vd .cmp b{font-variant-numeric:tabular-nums}
@media(max-width:860px){.vd{grid-template-columns:1fr}.vd .l{border-right:0;padding-right:0;border-bottom:1px solid var(--rule)}.vd .r{padding-left:0}}
/* figures */
.fg{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);background:#fff}
.fg>div{padding:1rem 1rem 1.05rem;border-left:1px solid var(--rule)}
.fg>div:first-child{border-left:0}
.fg .l{font-size:.76rem;font-weight:600;color:var(--sub)}
.fg .v{font-size:1.65rem;font-weight:800;letter-spacing:-.02em;margin:.3rem 0 .2rem;font-variant-numeric:tabular-nums;color:var(--ink)}
.fg .v small{font-size:.8rem;font-weight:700;color:var(--mut);margin-left:.15rem}
.fg .v.r{color:var(--red)}.fg .v.bl{color:var(--blue)}
.fg .s{font-size:.74rem;color:var(--mut);line-height:1.5;word-break:keep-all}
@media(max-width:1000px){.fg{grid-template-columns:repeat(3,minmax(0,1fr))}.fg>div:nth-child(4){border-left:0}.fg>div:nth-child(n+4){border-top:1px solid var(--rule)}}
/* section head */
.sh{display:flex;align-items:baseline;justify-content:space-between;gap:1rem;margin:2.6rem 0 .9rem;flex-wrap:wrap}
.sh .xh3{font-size:1.2rem;font-weight:800;letter-spacing:-.02em;margin:0;color:var(--ink)}
.sh span{font-size:.8rem;color:var(--mut);word-break:keep-all}
/* table */
.tb{width:100%;border-collapse:collapse;font-size:.9rem;background:#fff;border-top:2px solid var(--ink)}
.tb th{font-size:.76rem;font-weight:700;color:var(--sub);text-align:center;padding:.65rem .7rem;border-bottom:1px solid var(--rule);white-space:nowrap}
.tb td{padding:.7rem .7rem;border-bottom:1px solid var(--rule);text-align:right;font-variant-numeric:tabular-nums;color:var(--ink)}
.tb td.c{text-align:center;word-break:keep-all}
.tb td.m{color:var(--sub);font-size:.82rem;text-align:center;word-break:keep-all}
.tb tr.hl td{background:var(--accs);font-weight:700}
.tb tr.sum td{font-weight:800;border-top:1.5px solid var(--ink);border-bottom:0}
/* bars */
.br{display:grid;gap:.75rem;background:#fff;border-top:2px solid var(--ink);padding:1.1rem 0 .4rem}
.br .r{display:grid;grid-template-columns:9.5rem minmax(0,1fr) 6.5rem;gap:1rem;align-items:center;font-size:.88rem}
.br .t{height:12px;background:var(--soft);position:relative;border-radius:99px;overflow:hidden}
.br .t i{position:absolute;top:0;bottom:0;border-radius:99px}
.br .r b{text-align:right;font-variant-numeric:tabular-nums}
.note{font-size:.8rem;color:var(--mut);margin-top:.6rem;word-break:keep-all}
/* risk list */
.rk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 2rem;border-top:2px solid var(--ink)}
@media(max-width:900px){.rk{grid-template-columns:1fr}}
.rk .xh4{font-size:.82rem;font-weight:800;color:var(--acc);margin:1rem 0 .2rem}
.rk .it{display:flex;gap:.8rem;align-items:flex-start;padding:.75rem 0;border-bottom:1px solid var(--rule)}
.rk .it div{flex:1;min-width:0}
.rk .it b{display:block;font-size:.9rem;color:var(--ink)}
.rk .it span{display:block;font-size:.8rem;color:var(--sub);margin-top:.15rem;line-height:1.5;word-break:keep-all}
.lv{flex:none;font-size:.72rem;font-weight:800;padding:.18rem .5rem;border-radius:4px;white-space:nowrap;margin-top:.1rem}
.lv.risk{color:var(--red);background:var(--reds)}.lv.chk{color:var(--amb);background:var(--ambs)}
.lv.bad{color:var(--blue);background:var(--blues)}.lv.ok{color:var(--ok);background:var(--oks)}
/* steps */
.sp{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;position:relative;border-top:2px solid var(--ink);padding-top:1.2rem}
@media(max-width:900px){.sp{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:1.2rem}}
.sp>div{padding-right:1.2rem}
.sp .n{display:inline-flex;width:28px;height:28px;border-radius:50%;border:1.5px solid var(--ink);align-items:center;justify-content:center;font-size:.8rem;font-weight:800;color:var(--ink);background:#fff}
.sp b{display:block;font-size:.95rem;margin:.6rem 0 .25rem;color:var(--ink)}
.sp span{font-size:.82rem;color:var(--sub);line-height:1.55;word-break:keep-all}
/* conclusion */
.cn{margin-top:2.6rem;background:var(--ink);color:#fff;padding:1.5rem 1.7rem;border-radius:4px}
.cn .k{font-size:.76rem;font-weight:700;letter-spacing:.06em;color:#9FD3C7}
.cn ul{margin:.6rem 0 0;padding:0;list-style:none;display:grid;gap:.4rem}
.cn li{position:relative;padding-left:1.1rem;font-size:.95rem;line-height:1.65;word-break:keep-all}
.cn li::before{content:"";position:absolute;left:0;top:.72em;width:6px;height:1.5px;background:#9FD3C7}
.cn b{color:#FFD98A;font-weight:800}
/* sources */
.sc{border-top:2px solid var(--ink)}
.sc .g{font-size:.78rem;font-weight:800;color:var(--acc);padding:1rem 0 .3rem}
.sc a{display:grid;grid-template-columns:minmax(0,13rem) minmax(0,1fr) auto;gap:1rem;align-items:center;padding:.85rem .2rem;border-bottom:1px solid var(--rule);text-decoration:none !important;color:var(--ink) !important;transition:background .15s}
.sc a:hover{background:var(--accs)}
.sc a b{font-size:.9rem}
.sc a span{font-size:.84rem;color:var(--sub);word-break:keep-all}
.sc a em{font-style:normal;font-size:.8rem;font-weight:700;color:var(--acc);white-space:nowrap}
@media(max-width:700px){.sc a{grid-template-columns:1fr auto}.sc a span{grid-column:1/-1;grid-row:2}}
.gap{height:2.4rem}
</style>""")

# ─────────────────────────────────────────────── password (Secrets PASSWORD)
try:
    _PW = str(st.secrets.get("PASSWORD", ""))
except Exception:
    _PW = ""
if _PW and not st.session_state.get("ok"):
    c = st.columns([1, 1.1, 1])[1]
    with c:
        html('<div style="height:16vh"></div><div class="mh" style="border-bottom-width:2px">'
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
    html(f'<div class="vd"><div class="l"><div class="tg {"g" if tone == "g" else ""}"><i></i>{tag}</div>'
         f'<div class="xh2 b">{title}</div><p class="b">{desc}</p></div>'
         f'<div class="r"><div class="lab">{lab}</div><div class="big">{big}<small>{unit}</small></div>'
         f'<div class="cmp">{cmp}</div></div></div>')


def figures(items):
    cls = {"r": " r", "b": " bl"}
    html('<div class="fg">' + "".join(
        f'<div><div class="l">{l}</div><div class="v{cls.get(c, "")}">{v}<small>{u}</small></div><div class="s">{s}</div></div>'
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
            t = (f'<i style="left:0;width:{a / mx * 100:.1f}%;background:{col};opacity:.28"></i>'
                 f'<i style="left:{a / mx * 100:.1f}%;width:{(b - a) / mx * 100:.1f}%;background:{col}"></i>')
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
     '<div class="d">2026.12.17 기준<br>검토 안건 2건</div></div>')

t1, t2 = st.tabs(["① 건강식품 D2C 지분 인수", "② 명동 매물 · 팝업 비용"])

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

    head("50% 지분 가격 비교", "억원 · 당사 추정은 정상화 영업이익 2~4억 × 2~3배, 현금·부채 반영 전")
    bars([("매도 측 제시", 10, 10, "#C8261B"), ("첫 납입 (무조건)", 5, 5, "#9A5B00"), ("당사 추정", 2.5, 5, "#1F4E46")], 11)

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

    head("매장 vs 팝업 · 연간 비용", "억원 · 매장은 임대 관련만 (인력·인테리어 별도) · 5년 운영 · 기회비용 8억 × 4%")
    bars([("매장 · 권리금 미회수", 3.68, 3.92, "#C8261B"), ("매장 · 50% 회수", 3.08, 3.32, "#9A5B00"),
          ("매장 · 전액 회수", 2.48, 2.72, "#9A5B00"), ("팝업 연 4회", 1.6, 2.8, "#1F4E46"),
          ("팝업 연 3회", 1.2, 2.1, "#1F4E46"), ("팝업 연 1회", 0.4, 0.9, "#1F4E46")], 4.2)
    html('<div class="note">매장은 연중 운영, 팝업 연 3회는 42일 운영 · 비용과 함께 예상 매출·수익성 비교 필요</div>')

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
