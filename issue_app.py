import streamlit as st

st.set_page_config(page_title="이슈사항 검토", page_icon="📌", layout="wide")


def html(markup: str):
    st.markdown(" ".join(l.strip() for l in markup.splitlines() if l.strip()), unsafe_allow_html=True)


html("""<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap');
html,body,[class*="css"],.stMarkdown,.stApp{font-family:"Noto Sans KR",system-ui,sans-serif}
.stApp{background:#F7F8FA}
.block-container{max-width:1280px;padding-top:2.2rem;padding-bottom:3rem}
header[data-testid="stHeader"],#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none !important}
.fc-note{font-size:.72rem;color:#98A2B3;margin-top:.5rem;word-break:keep-all}
.pg-head{display:flex;align-items:center;gap:.9rem;margin:0 0 .6rem}
.pg-head .ico{width:48px;height:48px;border-radius:14px;background:#FFF4ED;display:flex;align-items:center;justify-content:center;color:#C4320A}
.pg-head .t{font-size:1.55rem;font-weight:800;color:#101828;line-height:1.2}
.pg-head .s{font-size:.85rem;color:#667085;margin-top:.15rem;word-break:keep-all}
.stTabs [data-baseweb="tab-list"]{gap:.3rem;border-bottom:1px solid #EAECF0}
.stTabs [data-baseweb="tab"]{height:44px;padding:0 1rem;font-weight:700}
</style>""")

# ── 비밀번호 (Streamlit Secrets에 PASSWORD 를 넣으면 잠김, 없으면 바로 열림) ──
try:
    _PW = str(st.secrets.get("PASSWORD", ""))
except Exception:
    _PW = ""
if _PW and not st.session_state.get("ok"):
    c = st.columns([1, 1.2, 1])[1]
    with c:
        html('<div style="height:12vh"></div><div class="pg-head"><div><div class="t">이슈사항 검토</div>'
             '<div class="s">비밀번호를 입력하세요</div></div></div>')
        pw = st.text_input("비밀번호", type="password", label_visibility="collapsed", placeholder="비밀번호")
        if st.button("열기", use_container_width=True, type="primary"):
            if pw == _PW:
                st.session_state["ok"] = True
                st.rerun()
            else:
                st.error("비밀번호가 맞지 않습니다.")
    st.stop()

ISSUE_ICON = '<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5"/><path d="M12 16.3v.2"/>'
MA_ICON = '<path d="M3 21h18"/><path d="M5 21V8l7-5 7 5v13"/><path d="M9 21v-6h6v6"/><path d="M9.5 10.5h5"/>'
MA_INFO = dict(target="건강식품 D2C (회사명 비공개)", src="IR Brief 2026.11 · 매도 측 제안(12.17)", asof="2026.12.17",
               verdict="분할 납입 구조는 수용 가능 → 조건 보완 후 협상",
               sub="1월 5억 무조건 납입 전 <span style='white-space:nowrap'>간이 실사</span> · <span style='white-space:nowrap'>달성 기준 명확화</span>"
                   "<br>납입 방식(증자/구주) 확인 · 50% 지분이므로 <span style='white-space:nowrap'>주주간 계약 필수</span>",
               range=(5, 10), norm=(2, 4), mult=(2, 3), ask_stake=50, ask_amt=10)
MA_OFFER = [  # 매도 측 분할 납입 제안 (시기, 금액, 조건, 누적)
    ("2027.1월", "5억", "조건 없음", "5억"),
    ("2027.4월", "3억", "1분기 매출 25억 · 영업이익 5억 달성", "8억"),
    ("2027.7월", "2억", "2분기 매출 35억 · 영업이익 7억 달성", "10억"),
]
MA_ASK = [  # 매도 측 제시 숫자 (구분, 값, 당사 확인)
    ("2026.6~12 예상", "매출 52억 · 영업이익 10억", "IR 기준 2026 예상 49.6억·10.89억과 비슷"),
    ("2026.12.1~16 실적", "매출 4.8억 · 공헌이익 1.06억", "공헌이익률 약 22% · 11월 9.4%에서 회복"),
    ("가치 산정", "연환산 매출 100억 · 영업이익 20억 · PER 1배", "7개월(6~12월) 단순 연환산 시 매출 89억·영업이익 17억 · 12월 추세 반영해야 100억·20억"),
    ("2027 예상", "매출 150억 · 영업이익 30억 (신규 브랜드 시 200억+)", "IR 계획(100억·10억)에서 한 달 만에 상향"),
    ("기타 제시", "전자담배 판매 협업 · 1월 헤어케어 브랜드 런칭", "시너지·신규 브랜드 자금 소요 검증 필요"),
]
MA_FIX = [  # 보완 요청
    ("1월 납입 전 간이 실사", "부가세 신고서·PG 정산·광고 계정·부채 · 첫 납입 3억 수준 협의"),
    ("달성 기준 명확화", "매출 VAT 제외 · 광고비 발생주의 · 당사 재무팀 또는 외부 회계사 확인"),
    ("납입 방식 확인", "신주 증자(회사로 입금)인지 구주 매입(대표에게 지급)인지"),
    ("주주간 계약", "주요 사항 동의권 · 재무자료 열람권 · 잔여 지분 매수 옵션"),
]
MA_KPI = [  # (라벨, 값, 단위, 설명, 색: up/dn/neg/""/warn)
    ("6~11월 누적 매출", "41.9", "억", "VAT 포함 · 런칭 6개월", ""),
    ("2026 예상 매출", "49.6", "억", "영업이익 10.89억(회사 제시)", ""),
    ("월매출 고점 대비", "−48", "%", "6월 9.3억 → 11월 약 4.9억(환산)", "dn"),
    ("공헌이익률", "9.4", "%", "6월 47.0% → 11월 9.4% → 12월(1~16일) 약 22%", "dn"),
    ("광고 효율 ROAS", "146", "%", "평균 196% → 12월 예상 · 손익분기 약 137%", "dn"),
    ("남성활력 의존도", "96.4", "%", "누적 매출 중 1개 브랜드 비중", "warn"),
]
MA_MONTHLY = [  # (월, 매출 백만원 VAT 포함, 공헌이익률 %)
    ("6월", 934.7, 47.0), ("7월", 925.9, 32.2), ("8월", 688.3, 18.3),
    ("9월", 589.8, 23.8), ("10월", 612.6, 23.2), ("11월", 485.4, 9.4),
]
MA_LEVEL = {  # 평가 → (글자색, 배경)
    "양호": ("#067647", "#ECFDF3"), "사업 다각화 가능": ("#067647", "#ECFDF3"),
    "확인 필요": ("#B54708", "#FFFAEB"), "검증 필요": ("#B54708", "#FFFAEB"), "검증 부족": ("#B54708", "#FFFAEB"),
    "실현 여부 불확실": ("#B54708", "#FFFAEB"),
    "부정적": ("#1D4ED8", "#EFF8FF"),
    "위험": ("#B42318", "#FEF3F2"), "실사 필수": ("#B42318", "#FEF3F2"), "낮음": ("#475467", "#F2F4F7"),
}
MA_CHECK = [  # (묶음, [(항목, 내용, 평가)])
    ("실적", [
        ("2026 예상 매출", "49.6억(VAT 포함)", "양호"),
        ("2026 예상 영업이익", "10.89억 · 4분기는 예상치", "검증 필요"),
        ("2027 사업계획", "IR 100억·10억 → 제안 150억·30억", "실현 여부 불확실"),
        ("매출 추이", "초기 대비 월매출 약 48% 감소", "부정적"),
        ("공헌이익률", "47% → 9.4%", "부정적"),
        ("광고 효율(ROAS)", "196% → 12월 예상 146%", "부정적"),
    ]),
    ("사업 구조", [
        ("사업 이력", "2026.6 런칭 · 운영 6개월", "검증 부족"),
        ("주요 사업", "남성활력 · 눈건강 · 발건강", "사업 다각화 가능"),
        ("광고비 의존도", "매출 대비 55~63%", "위험"),
        ("브랜드 의존도", "남성활력 96.4%", "위험"),
        ("공급 안정성", "8월 재고 부족 · 독점공급 MOU 단계", "위험"),
        ("고객 DB", "31,545명 · 재구매율 미공개", "검증 필요"),
    ]),
    ("검증 · 법률", [
        ("회사 정보", "법인명·대표자·브랜드명 비공개", "확인 필요"),
        ("재무 신뢰성", "외부감사 대상 아님 · 자체 작성 요약손익만", "위험"),
        ("회계·세무", "매출 과대계상 · 비용·부채 누락 가능성", "실사 필수"),
        ("법적 리스크", "건강기능식품 미인정 제품의 효능 광고(식품표시광고법)", "실사 필수"),
        ("당사 시너지", "매도 측: 마케팅팀이 전자담배 판매 가능 · 전자담배 광고 규제상 실효성 확인", "검증 필요"),
    ]),
]
MA_VALUE = [  # (구분, 연간 영업이익 억)
    ("수익성 악화", 1), ("보수적 정상화", 2), ("기본 시나리오", 3), ("정상화 성공", 4), ("회사 목표 달성", 10),
]
MA_ROAS = [1.30, 1.37, 1.46, 1.59, 1.96]   # 2027 계획 구조(매출 100억 기준) 손익 민감도
MA_STEPS = [
    ("1", "기업 정보", "NDA → 회사명·등기부·매도 희망가"),
    ("2", "숫자 검증", "부가세 신고서·PG 정산·광고 원자료·부채"),
    ("3", "사업 검증", "재구매율·반품률·공급 본계약"),
    ("4", "법률 검토", "효능 광고·제품 분류·상표권"),
    ("5", "납입·계약 구조", "1월 납입 전 실사 · 달성 기준 정의 · 주주간 계약"),
]
MA_CSS = """<style>
.ma-hero{display:flex;gap:1rem;align-items:stretch;margin:.4rem 0 1rem;flex-wrap:wrap}
.ma-vd{flex:1 1 420px;border-radius:16px;padding:1.1rem 1.3rem;background:linear-gradient(135deg,#FEF3F2 0%,#FFFFFF 70%);border:1px solid #FECDCA}
.ma-vd .k{font-size:.74rem;font-weight:800;color:#B42318;letter-spacing:.02em}
.ma-vd .t{font-size:1.45rem;font-weight:800;color:#101828;margin-top:.3rem;word-break:keep-all}
.ma-vd .s{font-size:.86rem;color:#475467;margin-top:.35rem;word-break:keep-all}
.ma-rg{flex:0 1 330px;border-radius:16px;padding:1.1rem 1.3rem;background:#fff;border:1px solid #EAECF0}
.ma-rg .k{font-size:.74rem;font-weight:800;color:#475467}
.ma-rg .v{font-size:1.9rem;font-weight:800;color:#101828;margin-top:.2rem;font-variant-numeric:tabular-nums}
.ma-rg .v small{font-size:.85rem;color:#667085;margin-left:.2rem}
.ma-rg .s{font-size:.78rem;color:#667085;margin-top:.2rem;line-height:1.55;word-break:keep-all}
.ma-kpi{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.6rem}
@media(max-width:1100px){.ma-kpi{grid-template-columns:repeat(3,minmax(0,1fr))}}
.ma-kpi>div{background:#fff;border:1px solid #EAECF0;border-radius:12px;padding:.8rem .9rem;min-width:0}
.ma-kpi .l{font-size:.72rem;font-weight:700;color:#475467;word-break:keep-all}
.ma-kpi .v{font-size:1.35rem;font-weight:800;color:#101828;margin-top:.3rem;font-variant-numeric:tabular-nums}
.ma-kpi .v small{font-size:.72rem;color:#667085;margin-left:.1rem}
.ma-kpi .v.dn{color:#1D4ED8}.ma-kpi .v.warn{color:#B42318}
.ma-kpi .s{font-size:.7rem;color:#667085;margin-top:.25rem;line-height:1.45;word-break:keep-all}
.ma-h{font-size:.95rem;font-weight:800;color:#101828;margin:1.3rem 0 .55rem;display:flex;align-items:baseline;gap:.5rem}
.ma-h span{font-size:.74rem;font-weight:600;color:#667085}
.ma-ck{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7rem}
@media(max-width:1000px){.ma-ck{grid-template-columns:1fr}}
.ma-ck>div{background:#fff;border:1px solid #EAECF0;border-radius:12px;padding:.75rem .9rem}
.ma-ck .g{font-size:.78rem;font-weight:800;color:#344054;margin-bottom:.35rem}
.ma-ck .r{display:flex;align-items:center;gap:.55rem;padding:.42rem 0;border-top:1px dashed #F2F4F7}
.ma-ck .r:first-of-type{border-top:0}
.ma-ck .r .n{flex:1;min-width:0}
.ma-ck .r .n b{display:block;font-size:.8rem;color:#101828}
.ma-ck .r .n i{display:block;font-style:normal;font-size:.72rem;color:#667085;margin-top:.1rem;word-break:keep-all}
.ma-ck .r em{flex:0 0 auto;font-style:normal;font-size:.7rem;font-weight:800;border-radius:6px;padding:.15rem .45rem;white-space:nowrap}
.ma-tb{width:100%;border-collapse:collapse;font-size:.82rem;background:#fff;border:1px solid #EAECF0;border-radius:12px;overflow:hidden}
.ma-tb th{background:#F9FAFB;color:#475467;font-weight:700;text-align:center;padding:.5rem .6rem;border-bottom:1px solid #EAECF0;white-space:nowrap}
.ma-tb td{padding:.48rem .6rem;border-bottom:1px solid #F2F4F7;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.ma-tb td.c{text-align:center}.ma-tb tr.hl td{background:#F5F8FF;font-weight:700}
.ma-tb td.neg{color:#D92D20;font-weight:700}
.ma-bar{position:relative;height:30px;background:#F2F4F7;border-radius:8px;margin:.3rem 0 .2rem}
.ma-bar .b{position:absolute;top:6px;height:18px;border-radius:5px;background:#D0D5DD}
.ma-bar .b.nego{background:#2E90FA;top:0;height:30px;opacity:.22;border:1px solid #2E90FA}
.ma-bar .b.norm{background:#1570EF}
.ma-bar .lb{position:absolute;top:34px;font-size:.68rem;color:#667085;transform:translateX(-50%);white-space:nowrap}
.ma-st{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:.6rem}
@media(max-width:1100px){.ma-st{grid-template-columns:1fr}}
.ma-st>div{background:#fff;border:1px solid #EAECF0;border-radius:12px;padding:.75rem .85rem}
.ma-st .no{display:inline-flex;width:22px;height:22px;border-radius:50%;background:#101828;color:#fff;font-size:.72rem;font-weight:800;align-items:center;justify-content:center}
.ma-st .t{font-size:.82rem;font-weight:800;color:#101828;margin:.4rem 0 .2rem}
.ma-st .s{font-size:.74rem;color:#475467;line-height:1.55;word-break:keep-all}
.ma-cl{background:#101828;color:#fff;border-radius:14px;padding:1rem 1.2rem;margin-top:1.2rem;font-size:.86rem;line-height:1.75;word-break:keep-all}
.ma-cl b{color:#FEC84B}
.ma-cl .hd{font-size:.8rem;font-weight:800;color:#FEC84B;margin-bottom:.35rem}
.ma-cl ul{margin:0 !important;padding:0 !important;list-style:none !important;display:grid;gap:.3rem}
.ma-cl li{position:relative;margin:0 !important;padding:0 0 0 .95rem !important;font-size:.86rem !important;line-height:1.65 !important;word-break:keep-all;overflow-wrap:break-word}
.ma-cl li::before{content:"";position:absolute;left:0;top:.68em;width:5px;height:5px;border-radius:50%;background:#98A2B3}
.ma-cl .nw,.ma-nt .nw{white-space:nowrap}
.ma-nt{margin:.55rem 0 0 !important;padding:0 !important;list-style:none !important}
.ma-nt li{margin:0 !important;padding:0 !important;font-size:.72rem !important;color:#98A2B3;line-height:1.6 !important;word-break:keep-all}
.ma-rg .pr{display:flex;flex-direction:column;gap:.5rem;margin-top:.35rem}
.ma-rg .pr>div{display:flex;justify-content:space-between;align-items:baseline;gap:.6rem;padding:.45rem .6rem;border-radius:9px}
.ma-rg .pr .a{background:#FEF3F2}.ma-rg .pr .b{background:#EFF8FF}
.ma-rg .pr span{font-size:.76rem;font-weight:700;color:#475467;word-break:keep-all}
.ma-rg .pr b{font-size:1.3rem;font-weight:800;font-variant-numeric:tabular-nums;white-space:nowrap}
.ma-rg .pr .a b{color:#B42318}.ma-rg .pr .b b{color:#1D4ED8}
.ma-rg .pr b small{font-size:.74rem;color:#667085;font-weight:600;margin-left:.15rem}
.ma-pb{display:grid;gap:.55rem;margin-top:.2rem}
.ma-pb .r{display:grid;grid-template-columns:8.5rem minmax(0,1fr) 7.5rem;gap:.7rem;align-items:center;font-size:.8rem}
.ma-pb .t{height:24px;background:#F2F4F7;border-radius:6px;position:relative;overflow:hidden}
.ma-pb .t i{position:absolute;top:0;bottom:0;border-radius:6px}
.ma-pb .r b{text-align:right;font-variant-numeric:tabular-nums}
.ma-sha{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem}
.ma-sha>div{background:#fff;border:1px solid #EAECF0;border-radius:10px;padding:.55rem .75rem}
.ma-sha b{display:block;font-size:.8rem;color:#101828}.ma-sha span{font-size:.72rem;color:#667085;word-break:keep-all}
</style>"""


def _ma_op(roas):
    """2027 계획 구조: 순매출 90.9 − 광고비(100/ROAS) − 변동비 11.6 − 고정비 6.41 (억원)"""
    return 90.9 - 100 / roas - 11.6 - 6.41


def render_ma():
    """이슈사항 › 인수 검토"""
    html(MA_CSS)
    I = MA_INFO
    html(f'<div style="font-size:.78rem;color:#667085;margin:.2rem 0 .1rem">대상 {I["target"]} · 자료 {I["src"]} · 검토일 {I["asof"]}</div>')

    lo, hi = I["range"]
    html('<div class="ma-hero">'
         f'<div class="ma-vd"><div class="k">종합 의견</div><div class="t">{I["verdict"]}</div><div class="s">{I["sub"]}</div></div>'
         f'<div class="ma-rg"><div class="k">50% 지분 가격 비교</div><div class="pr">'
         f'<div class="a"><span>매도 측 제시 (확정 5억 + 조건부 5억)</span><b>최대 {I["ask_amt"]}<small>억</small></b></div>'
         f'<div class="b"><span>당사 추정 (회사 전체 {lo}~{hi}억)</span><b>{lo / 2:g}~{hi / 2:g}<small>억</small></b></div></div>'
         f'<div class="s" style="margin-top:.45rem">매도 측은 연환산 영업이익 20억 × PER 1배 · 당사는 정상화 이익 {I["norm"][0]}~{I["norm"][1]}억 × {I["mult"][0]}~{I["mult"][1]}배 · 현금·부채 반영 전</div></div>'
         '</div>')

    html('<div class="ma-kpi">' + "".join(
        f'<div><div class="l">{l}</div><div class="v {c}">{v}<small>{u}</small></div><div class="s">{s}</div></div>'
        for l, v, u, s, c in MA_KPI) + '</div>')

    # 검토 항목
    html('<div class="ma-h">검토 항목 평가<span>빨강 위험·실사 필수 · 주황 검증 필요 · 파랑 부정적 추세 · 초록 양호</span></div>')
    cols = []
    for g, items in MA_CHECK:
        rows = ""
        for n, d, lv in items:
            fc, bg = MA_LEVEL.get(lv, ("#475467", "#F2F4F7"))
            rows += f'<div class="r"><div class="n"><b>{n}</b><i>{d}</i></div><em style="color:{fc};background:{bg}">{lv}</em></div>'
        cols.append(f'<div><div class="g">{g}</div>{rows}</div>')
    html('<div class="ma-ck">' + "".join(cols) + '</div>')

    # 기업가치
    c1, c2 = st.columns([1.15, 1], gap="medium")
    m0, m1 = I["mult"]
    with c1:
        html(f'<div class="ma-h">정상화 영업이익 기준 기업가치<span>평가 배수 {m0}~{m1}배 (자체 협상 기준)</span></div>')
        body = ""
        for nm, op in MA_VALUE:
            hl = ' class="hl"' if I["norm"][0] <= op <= I["norm"][1] else ""
            body += (f'<tr{hl}><td class="c">{nm}</td><td>{op:,.0f}억</td><td class="c">{m0}~{m1}배</td>'
                     f'<td>{op * m0:,.0f}~{op * m1:,.0f}억</td><td>{op * m0 / 2:g}~{op * m1 / 2:g}억</td></tr>')
        html('<table class="ma-tb"><tr><th>구분</th><th>연간 영업이익</th><th>배수</th><th>영업가치(100%)</th><th>50% 지분</th></tr>'
             + body + '</table>'
             f'<div style="font-size:.72rem;color:#667085;margin-top:.45rem;word-break:keep-all">매도 측 20억(100%) = 이익 10억 × 2배 · '
             f'정상화 이익 {I["norm"][0]}~{I["norm"][1]}억 기준으로는 {20 // I["norm"][1]}~{20 // I["norm"][0]}배</div>')
    with c2:
        html('<div class="ma-h">광고 효율별 2027 영업이익<span>회사 계획 구조 · 매출 100억 기준</span></div>')
        body = ""
        for r in MA_ROAS:
            op = _ma_op(r)
            note = ("손익분기" if abs(op) < .5 else "회사 목표" if abs(op - 10) < .5 else "12월 예상 수준" if r == 1.46
                    else "6~11월 평균" if r == 1.96 else "")
            body += (f'<tr{" class=hl" if r == 1.46 else ""}><td class="c">{r * 100:.0f}%</td>'
                     f'<td class="{"neg" if op < -0.5 else ""}">{"≈ 0억" if abs(op) < .5 else f"{op:,.1f}억"}</td><td class="c">{note}</td></tr>')
        html('<table class="ma-tb"><tr><th>ROAS</th><th>영업이익</th><th>비고</th></tr>' + body + '</table>'
             '<div style="font-size:.72rem;color:#667085;margin-top:.45rem;word-break:keep-all">ROAS 10%p ≈ 영업이익 4~5억 · 이익이 광고 효율 하나에 달려 있음</div>')

    # 매도 측 제안
    html('<div class="ma-h">매도 측 제안 (12.17)<span>50% 지분 · 분할 납입 · 미달성 시 추가 납입 의무 없음</span></div>')
    p1, p2 = st.columns([1, 1.15], gap="medium")
    with p1:
        body = "".join(f'<tr><td class="c">{a}</td><td class="c" style="white-space:normal;word-break:keep-all">{b}</td>'
                       f'<td class="c" style="white-space:normal;word-break:keep-all;color:#667085">{c}</td></tr>' for a, b, c in MA_ASK)
        html('<table class="ma-tb"><tr><th>구분</th><th>매도 측 숫자</th><th>당사 확인</th></tr>' + body + '</table>')
    with p2:
        body = "".join(f'<tr{" class=hl" if i == 0 else ""}><td class="c">{a}</td><td>{b}</td>'
                       f'<td class="c" style="white-space:normal;word-break:keep-all">{c}</td><td>{d}</td></tr>'
                       for i, (a, b, c, d) in enumerate(MA_OFFER))
        html('<table class="ma-tb"><tr><th>납입 시기</th><th>금액</th><th>조건</th><th>누적</th></tr>' + body + '</table>'
             '<div style="font-size:.72rem;color:#667085;margin-top:.45rem;word-break:keep-all">'
             '목표 달성 시 연환산 영업이익 20~28억 수준 → 10억은 이익 대비 낮은 가격 · 미달성 시 5억에서 멈춤</div>')

    html('<div class="ma-h">검토 의견<span>좋은 점 · 우려 · 보완 요청</span></div>')
    q1, q2 = st.columns([1, 1.15], gap="medium")
    with q1:
        pros = [("좋은 점", "#067647", "#ECFDF3", "실적 연동 분할 납입 → 목표 미달 시 5억에서 멈춤"),
                ("우려", "#B42318", "#FEF3F2", "1월 5억은 실사 없이 무조건 납입 · 당사 추정 50% 가치(2.5~5억)의 최상단"),
                ("우려", "#B42318", "#FEF3F2", "2027 계획이 IR 100억·10억 → 150억·30억으로 한 달 만에 상향"),
                ("우려", "#B42318", "#FEF3F2", "달성 판단을 자체 숫자로 하면 광고비 이연·매출 당겨잡기 가능")]
        html('<div class="ma-ck" style="grid-template-columns:1fr"><div>' + "".join(
            f'<div class="r"><div class="n"><i style="font-size:.8rem;color:#101828">{d}</i></div>'
            f'<em style="color:{fc};background:{bg}">{t}</em></div>' for t, fc, bg, d in pros) + '</div></div>')
    with q2:
        html('<div class="ma-sha">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in MA_FIX) + '</div>')

    # 다음 단계
    html('<div class="ma-h">인수 전 확인 순서<span>모두 통과해야 가격 협상</span></div>')
    html('<div class="ma-st">' + "".join(
        f'<div><span class="no">{n}</span><div class="t">{t}</div><div class="s">{s}</div></div>' for n, t, s in MA_STEPS) + '</div>')

    html('<div class="ma-cl"><div class="hd">결론</div><ul>'
         '<li>매도 측 제안: <span class="nw">50% 지분 최대 10억</span> = <span class="nw">1월 5억</span> + <span class="nw">실적 달성 시 4월 3억·7월 2억</span></li>'
         '<li>숫자 신뢰성·수익성 하락·광고 의존·법적 리스크로 <b class="nw">현재 투자가치 불분명</b> · 첫 5억은 무조건 납입이라 <b class="nw">납입 전 간이 실사</b> 필요</li>'
         '<li>달성 기준(<span class="nw">VAT 제외</span>·<span class="nw">광고비 발생주의</span>·<span class="nw">당사 확인</span>)과 <span class="nw">납입 방식(증자/구주)</span> 확정</li>'
         '<li>50%는 경영권이 아니므로 <b class="nw">주주간 계약 필수</b></li></ul></div>')
    html('<ul class="ma-nt"><li>※ 당사 추정은 현금·부채 반영 전 예비 가치 · 배수 2~3배는 자체 협상 기준</li>'
         '<li>※ 첫 납입 3억 수준 협의는 당사 협상안</li></ul>')


MA_LEVEL.setdefault("사전 확인 필수", ("#B42318", "#FEF3F2"))
PU_INFO = dict(target="명동 충무로1가 22-10 (1층 17평 · 지하 11평)",
               req="제조사 팝업 지원 관련 타사 팝업 비용(임대·집기·인력)", asof="2026.12.17")
PU_KPI = [  # (라벨, 값, 단위, 설명, 색)
    ("매물 월세", "1,800~2,000", "만", "하루 약 60~67만 · 명동 1층 팝업 대관가보다 낮음", ""),
    ("권리금", "6", "억", "1층 평당 약 3,529만 · 조율 불가 입장", "warn"),
    ("초기 투입자금", "8", "억", "권리금 6억 + 보증금 2억 · 인테리어 별도", "warn"),
    ("매장 연 실질 부담", "3.7~3.9", "억", "임대 관련만 · 권리금 미회수 · 기회비용 포함", "warn"),
    ("팝업 연 3회", "1.2~2.1", "억", "회당 2주 · 임대·집기·인력 포함", ""),
    ("담배소매인 거리", "100", "m", "인근 위베이프 1호점 · 지정 가능 여부 미확인", "warn"),
]
PU_COST = [  # (구분, 1주, 2주, 1개월) 만원
    ("임대료", "600~1,500", "1,000~3,000", "2,000~5,000"),
    ("인테리어·집기", "1,500~3,500", "1,500~3,500", "2,000~4,000"),
    ("운영 인력 (3~4명)", "300~600", "700~1,200", "1,200~2,000"),
    ("기타 (기획·철거·마케팅)", "300~700", "500~1,000", "700~1,500"),
]
PU_COST_SUM = ("합계", "2,700~6,300", "3,700~8,700", "5,900~12,500")
PU_RENT = [  # (상권, 규모, 시세)
    ("성수 핵심 (연무장길)", "50평", "일 약 1,000만"),
    ("성수 이면도로", "50평", "일 200~300만"),
    ("성수 소형 (2024)", "10~20평대", "주 500~1,600만"),
    ("성수 최고가", "대형", "일 최대 2,500만"),
    ("명동 메인거리", "1층 4평", "일 25만~"),
    ("명동 메인 초입", "3층 30평", "일 50만~"),
    ("명동/남산", "1층 100평", "일 500만~"),
    ("명동 15~30평 (환산)", "1층", "일 약 80~200만"),
]
PU_YEAR = [  # (권리금 회수율, 월세 연, 권리금 배분, 기회비용, 합계) 억
    ("미회수", "2.16~2.40", "1.20", "0.32", "3.68~3.92"),
    ("50% 회수", "2.16~2.40", "0.60", "0.32", "3.08~3.32"),
    ("전액 회수", "2.16~2.40", "0", "0.32", "2.48~2.72"),
]
PU_CHECK = [
    ("매물 조건", [
        ("월세", "1,800~2,000만 · 주변 대비 저렴", "양호"),
        ("입지", "명동 메인 · 유니클로 앞 · 외국인 유동", "양호"),
        ("권리금", "6억 · 6개월 미계약 · 약국 5.5억 제안 거절", "위험"),
    ]),
    ("공간 활용", [
        ("지하 11평", "경사 높고 입구 좁아 창고 활용 어려움", "부정적"),
        ("간판·파사드", "노출 영역이 작음", "부정적"),
        ("실사용 면적", "사실상 1층 17평", "확인 필요"),
    ]),
    ("규제 · 회수", [
        ("담배소매인 지정", "서울 100m 기준 · 인근 전자담배 매장", "사전 확인 필수"),
        ("기존 업소 특례", "거리 제한 2년 유예 업소 포함 여부", "확인 필요"),
        ("권리금 회수", "퇴점 시 회수 여부 불확실", "위험"),
    ]),
]
PU_STEPS = [
    ("1", "제조사 실제 지원 내역", "타사 팝업 장소·평수·기간·지원금액 확보"),
    ("2", "소매인 지정 사전 확인", "중구청 거리 기준·특례 업소 포함 여부"),
    ("3", "권리금 인하 협상", "6개월 공실·5.5억 거절 → 협상 여지"),
    ("4", "계약 특약", "지정 불가 시 해제·반환 (임대인·양도인 모두)"),
]
PU_SRC = [  # (묶음, [(출처, 근거 수치, URL)])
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
        ("크몽", "10평 이상 팝업 세팅·철수 패키지 800만", "https://kmong.com/gig/773375"),
    ]),
    ("담배소매인 규제", [
        ("서울시", "담배소매인 지정거리 100m 이상", "https://news.seoul.go.kr/economy/archives/500839"),
        ("경기일보", "기존 합성니코틴 업소 거리 제한 2년 유예 특례", "https://www.kyeonggi.com/article/20260330580455"),
    ]),
]


def render_popup():
    """이슈사항 › 명동 매물 · 팝업 비용"""
    html(MA_CSS)
    html('<style>.pu-src{display:grid;gap:1rem;margin-top:.2rem}'
         '.pu-src h4{font-size:.82rem !important;font-weight:800 !important;color:#0E7090 !important;margin:0 0 .45rem !important;padding:0 !important;line-height:1.4 !important}'
         '.pu-src .g{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:.6rem}'
         '.pu-src a{display:flex;flex-direction:column;gap:.2rem;padding:.75rem .9rem;border:1px solid #EAECF0;border-radius:12px;'
         'background:#fff;color:#101828 !important;text-decoration:none !important;transition:all .15s}'
         '.pu-src a:hover{border-color:#0E7090;box-shadow:0 8px 20px -12px rgba(14,112,144,.55);transform:translateY(-1px)}'
         '.pu-src a .t{display:flex;justify-content:space-between;align-items:center;gap:.6rem}'
         '.pu-src a b{font-size:.85rem}'
         '.pu-src a .go{flex:none;font-size:.72rem;font-weight:700;color:#fff;background:#0E7090;border-radius:999px;padding:.15rem .65rem}'
         '.pu-src a .d{font-size:.78rem;color:#344054;word-break:keep-all}'
         '.pu-src a .u{font-size:.7rem;color:#667085}'
         '.ma-tb td.l{text-align:center;white-space:normal;word-break:keep-all}'
         '.ma-tb tr.sum td{background:#101828;color:#fff;font-weight:800}</style>')
    I = PU_INFO
    html(f'<div style="font-size:.78rem;color:#667085;margin:.2rem 0 .1rem;word-break:keep-all">'
         f'대상 {I["target"]} · 요청 {I["req"]} · 검토일 {I["asof"]}</div>')

    html('<div class="ma-hero">'
         '<div class="ma-vd"><div class="k">종합 의견</div><div class="t">현 조건 계약 보류 · 팝업으로 먼저 검증</div>'
         '<div class="s">월세는 낮지만 권리금 6억 부담이 크고, 담배소매인 지정과 권리금 회수가 불확실</div></div>'
         '<div class="ma-rg"><div class="k">팝업 2주 예상 비용 (15~30평)</div><div class="v">3,700~8,700<small>만원</small></div>'
         '<div class="s">임대·집기·인력·기타 포함 · VAT 별도 · 시장 시세 기반 추정</div></div>'
         '</div>')

    html('<div class="ma-kpi">' + "".join(
        f'<div><div class="l">{l}</div><div class="v {c}">{v}<small>{u}</small></div><div class="s">{s}</div></div>'
        for l, v, u, s, c in PU_KPI) + '</div>')

    c1, c2 = st.columns([1.15, 1], gap="medium")
    with c1:
        html('<div class="ma-h">팝업 예상 비용<span>15~30평 · 브랜드 연출형 · 만원 · VAT 별도</span></div>')
        body = "".join(f'<tr><td class="l">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in PU_COST)
        a, b, c, d = PU_COST_SUM
        body += f'<tr class="sum"><td class="c">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>'
        html('<table class="ma-tb"><tr><th>구분</th><th>1주</th><th>2주</th><th>1개월</th></tr>' + body + '</table>')
    with c2:
        html('<div class="ma-h">상권별 팝업 임대 시세<span>명동은 대관 플랫폼 평일 시작가</span></div>')
        body = ""
        for a, b, c in PU_RENT:
            hl = ' class="hl"' if "환산" in a else ""
            body += f'<tr{hl}><td class="l">{a}</td><td class="c">{b}</td><td>{c}</td></tr>'
        html('<table class="ma-tb"><tr><th>상권</th><th>규모</th><th>시세</th></tr>' + body + '</table>')

    html('<div class="ma-h">명동 매물 vs 팝업 · 연간 비교<span>억원 · 매장은 임대 관련만(인력·인테리어 별도) · 5년 운영 · 기회비용 8억×4%</span></div>')
    d1, d2 = st.columns([1.5, 1], gap="medium")
    with d1:
        body = ""
        for i, (a, b, c, d, e) in enumerate(PU_YEAR):
            body += (f'<tr{" class=hl" if i == 0 else ""}><td class="c">{a}</td><td>{b}</td><td>{c}</td>'
                     f'<td>{d}</td><td>{e}</td></tr>')
        html('<table class="ma-tb"><tr><th>권리금</th><th>월세(연)</th><th>권리금 배분</th><th>기회비용</th>'
             '<th>연 실질 부담</th></tr>' + body + '</table>')
    with d2:
        html('<table class="ma-tb"><tr><th>팝업</th><th>운영일</th><th>연 비용</th></tr>'
             '<tr><td class="c">연 1회</td><td class="c">14일</td><td>0.4~0.9</td></tr>'
             '<tr class="hl"><td class="c">연 3회</td><td class="c">42일</td><td>1.2~2.1</td></tr>'
             '<tr><td class="c">연 4회</td><td class="c">56일</td><td>1.6~2.8</td></tr></table>'
             '<div style="font-size:.72rem;color:#667085;margin-top:.45rem;word-break:keep-all">'
             '매장은 연중 운영 · 비용과 함께 예상 매출·수익성 비교 필요</div>')

    html('<div class="ma-h">매물 검토 항목<span>빨강 위험·필수 확인 · 주황 확인 필요 · 파랑 부정적 · 초록 양호</span></div>')
    cols = []
    for g, items in PU_CHECK:
        rows = ""
        for n, dsc, lv in items:
            fc, bg = MA_LEVEL.get(lv, ("#475467", "#F2F4F7"))
            rows += f'<div class="r"><div class="n"><b>{n}</b><i>{dsc}</i></div><em style="color:{fc};background:{bg}">{lv}</em></div>'
        cols.append(f'<div><div class="g">{g}</div>{rows}</div>')
    html('<div class="ma-ck">' + "".join(cols) + '</div>')

    html('<div class="ma-h">계약 검토 전 확인 순서</div>')
    html('<div class="ma-st" style="grid-template-columns:repeat(4,minmax(0,1fr))">' + "".join(
        f'<div><span class="no">{n}</span><div class="t">{t}</div><div class="s">{s}</div></div>' for n, t, s in PU_STEPS) + '</div>')

    html('<div class="ma-cl"><div class="hd">결론</div><ul>'
         '<li>권리금 6억을 지급하면서까지 서둘러 계약할 필요성은 낮음</li>'
         '<li><b class="nw">제조사 지원 팝업</b>으로 <b class="nw">매출·상권 먼저 검증</b></li>'
         '<li>장기 매장 검토 시 <span class="nw">소매인 지정 확인</span> · <span class="nw">권리금 인하</span> · <span class="nw">반환 특약</span> 선행</li></ul></div>')
    html('<div class="ma-h">출처<span>카드를 누르면 원문이 새 창으로 열림</span></div>')
    grp = ""
    for g, items in PU_SRC:
        cards = "".join(
            f'<a href="{u}" target="_blank" rel="noopener"><span class="t"><b>{n}</b><span class="go">보기 ↗</span></span>'
            f'<span class="d">{d}</span><span class="u">{u.split("//")[1].split("/")[0].replace("www.", "")}</span></a>'
            for n, d, u in items)
        grp += f'<div><h4>{g}</h4><div class="g">{cards}</div></div>'
    html('<div class="pu-src">' + grp + '</div>')


# 최종 보고 기준 결론으로 맞춤
MA_INFO["verdict"] = "투자가치 불분명 → 실사 전 결정 보류"
MA_INFO["sub"] = ("숫자 검증 안 됨 · 수익성 하락 · 광고·단일 브랜드 의존 · 1월 5억 무조건 납입"
                  "<br>진행 시 <span style='white-space:nowrap'>납입 전 간이 실사</span> · "
                  "<span style='white-space:nowrap'>달성 기준 명확화</span> · <span style='white-space:nowrap'>주주간 계약 필수</span>")

html('<div class="pg-head"><div class="ico" style="background:#FEF3F2;color:#B42318"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" '
     'stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">' + ISSUE_ICON + '</svg></div>'
     '<div><div class="t">이슈사항 검토</div><div class="s">2026.12.17 · 검토 중인 주요 사안 2건</div></div></div>')
t1, t2 = st.tabs(["인수 검토 · 건강식품 D2C", "명동 매물 · 팝업 비용"])
with t1:
    render_ma()
with t2:
    render_popup()
