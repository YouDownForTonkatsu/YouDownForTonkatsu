"""README용 SVG 카드 생성기.

글꼴(Pretendard, JetBrains Mono)을 쓰인 글자만 잘라 SVG 안에 넣기 때문에
보는 사람 컴퓨터에 글꼴이 없어도 똑같이 보입니다.

실행: pip install fonttools brotli && python tools/gen.py
"""
import base64
import io
import os
from html import escape

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'assets')
FONTS = os.path.join(os.path.dirname(__file__), 'fonts')
SCREENS = os.path.join(os.path.dirname(__file__), 'screens')

FONT_FILES = {
    ('sans', 400): 'Pretendard-Regular.otf',
    ('sans', 500): 'Pretendard-Medium.otf',
    ('sans', 700): 'Pretendard-Bold.otf',
    ('sans', 800): 'Pretendard-ExtraBold.otf',
    ('mono', 500): 'jetbrains-mono-latin-500-normal.woff2',
    ('mono', 700): 'jetbrains-mono-latin-700-normal.woff2',
}
FAMILY = {'sans': 'Pret', 'mono': 'JBM'}
FALLBACK = {'sans': "'Apple SD Gothic Neo','Malgun Gothic',sans-serif", 'mono': 'Consolas,monospace'}

BG, PANEL, INK, SUB, MUTED, AQUA, CORAL, LINE = (
    '#0A141D', '#0E1C28', '#F1F6F9', '#A8BDC9', '#5E7888', '#56D2E1', '#FF7A59', '#1C3040')

_fonts = {}
_used = {}


def font(fam, wt):
    key = (fam, wt)
    if key not in _fonts:
        _fonts[key] = TTFont(os.path.join(FONTS, FONT_FILES[key]))
    return _fonts[key]


def measure(text, size, fam='sans', wt=400, spacing=0):
    f = font(fam, wt)
    cmap, hmtx, upm = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
    total = 0
    for ch in text:
        g = cmap.get(ord(ch))
        total += (hmtx[g][0] if g else upm * 0.5) / upm * size
    return total + spacing * max(len(text) - 1, 0)


def t(x, y, s, size, fill, wt=400, fam='sans', anchor='start', spacing=0, cls=''):
    if fam == 'mono':
        wt = 700 if wt >= 600 else 500
    _used.setdefault((fam, wt), set()).update(s)
    c = f' class="{cls}"' if cls else ''
    sp = f' letter-spacing="{spacing}"' if spacing else ''
    return (f'<text x="{x:.1f}" y="{y}" font-family="{FAMILY[fam]},{FALLBACK[fam]}" font-size="{size}" '
            f'font-weight="{wt}" fill="{fill}" text-anchor="{anchor}"{sp}{c}>{escape(s)}</text>')


def font_css():
    rules = []
    for (fam, wt), chars in sorted(_used.items()):
        f = TTFont(os.path.join(FONTS, FONT_FILES[(fam, wt)]))
        opts = Options()
        opts.flavor = 'woff2'
        opts.layout_features = ['kern', 'liga']
        opts.name_IDs = []
        sub = Subsetter(opts)
        sub.populate(text=''.join(chars) + ' ')
        sub.subset(f)
        f.flavor = 'woff2'
        buf = io.BytesIO()
        f.save(buf)
        b64 = base64.b64encode(buf.getvalue()).decode()
        rules.append(f"@font-face{{font-family:{FAMILY[fam]};font-weight:{wt};"
                     f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
    return ''.join(rules)


def chips(x, y, items, size=12.5):
    out, cx, h = [], x, round(size * 2.25)
    for it in items:
        cw = measure(it, size, 'mono', 500) + 28
        out.append(f'<rect x="{cx:.1f}" y="{y}" width="{cw:.1f}" height="{h}" rx="{h / 2}" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
        out.append(t(cx + cw / 2, y + h / 2 + size * 0.35, it, size, SUB, 500, 'mono', 'middle'))
        cx += cw + 8
    return ''.join(out)


def save(name, body, W, H, extra_css=''):
    css = font_css() + extra_css
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<style>{css}</style>'
           f'<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>'
           f'<g clip-path="url(#r)">{body}</g></svg>')
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(svg)
    _used.clear()


def screen(name, x, y, w, cls=''):
    """앱 화면 사진을 휴대폰 모양으로 잘라 넣는다. (tools/screens/*.jpg, 440x845)"""
    with open(os.path.join(SCREENS, name + '.jpg'), 'rb') as f:
        b64 = base64.b64encode(f.read()).decode()
    h, r = w * 845 / 440, w * 0.125
    return (f'<g class="{cls}"><clipPath id="{name}"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r:.1f}"/></clipPath>'
            f'<image href="data:image/jpeg;base64,{b64}" x="{x}" y="{y}" width="{w}" height="{h:.1f}" clip-path="url(#{name})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r:.1f}" fill="none" stroke="#2B4557" stroke-width="5"/></g>')


def header():
    W, H = 1200, 480
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    for y in (96, 192, 288, 384):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{AQUA}" stroke-width="2" stroke-dasharray="16 12" opacity="0.1"/>')
    b.append(t(64, 104, 'FLUTTER · ANDROID DEVELOPER', 19, AQUA, 700, 'mono', spacing=2))
    b.append(t(60, 200, '이용범', 88, INK, 800, spacing=-3))
    b.append(t(64, 256, '수영 훈련 앱을 2인 팀으로 만들어', 27, SUB, 500, spacing=-0.5))
    b.append(t(64, 294, '두 스토어에 출시하고 운영합니다', 27, SUB, 500, spacing=-0.5))
    x = 64
    for num, lab in (('127명', '가입자'), ('2곳', 'App Store · Google Play'), ('2인', '개발 팀')):
        b.append(t(x, 388, num, 42, INK, 800, spacing=-1.5))
        b.append(t(x, 420, lab, 18, SUB, 500, spacing=-0.2))
        x += max(measure(num, 42, 'sans', 800), measure(lab, 18, 'sans', 500)) + 44
    b.append(f'<g class="m"><rect x="64" y="448" width="72" height="6" rx="3" fill="{CORAL}"/></g>')
    b.append(screen('home', 668, 112, 226))
    b.append(screen('timer', 916, 48, 226))
    # 움직임은 장식인 코랄색 막대에만 쓰고, 글자는 처음부터 보이게 둔다.
    save('header.svg', ''.join(b), W, H,
         '.m{animation:m 7s ease-in-out infinite}@keyframes m{0%,100%{transform:translateX(0)}50%{transform:translateX(440px)}}'
         '@media (prefers-reduced-motion:reduce){.m{animation:none}}')


def button(name, label, hot=False):
    W, H = 288, 72
    b = [f'<rect width="{W}" height="{H}" fill="{CORAL if hot else PANEL}"/>',
         t(W / 2, 45, label, 24, BG if hot else INK, 700, anchor='middle', spacing=-0.3)]
    save(name, ''.join(b), W, H)


def watch():
    """화면이 꺼진 워치의 출발 진동 지연, 수정 전과 후."""
    W, H = 1200, 330
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>',
         t(48, 68, '화면이 꺼진 워치의 출발 진동 지연', 28, INK, 800, spacing=-0.6),
         t(W - 48, 66, '개발 중인 앱 · 실기기 테스트', 19, SUB, 500, anchor='end', spacing=-0.2)]
    full = 700
    b.append(t(48, 152, '수정 전', 23, SUB, 500))
    b.append(f'<rect x="150" y="124" width="{full * 15 / 23:.1f}" height="42" fill="{CORAL}"/>')
    b.append(f'<rect x="{150 + full * 15 / 23:.1f}" y="124" width="{full * 8 / 23:.1f}" height="42" fill="{CORAL}" opacity="0.45"/>')
    b.append(t(876, 160, '15~23초', 42, CORAL, 800, spacing=-1))
    b.append(t(48, 236, '수정 후', 23, SUB, 500))
    b.append(f'<rect x="150" y="208" width="3" height="42" fill="{AQUA}"/>')
    b.append(t(876, 244, '0.04초 이내', 42, AQUA, 800, spacing=-1))
    b.append(t(48, 296, '실기기 로그로 삼성 배터리 관리가 앱을 멈추는 것을 확인하고, 출발 시각마다 AlarmManager로 깨우게 변경', 20, SUB, 400, spacing=-0.4))
    save('watch.svg', ''.join(b), W, H)


def card(name, period, title, desc, roles, stack, link):
    W, H = 600, 372
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>',
         t(36, 58, period, 18, SUB, 500, spacing=-0.1),
         t(35, 108, title, 35, INK, 800, spacing=-1),
         t(36, 148, desc, 20, SUB, 400, spacing=-0.4)]
    for i, r in enumerate(roles):
        y = 204 + i * 34
        b.append(f'<rect x="36" y="{y - 8}" width="10" height="3" rx="1.5" fill="{CORAL}"/>')
        b.append(t(58, y, r, 20, INK, 500, spacing=-0.4))
    b.append(chips(36, H - 72, stack, 16))
    b.append(t(W - 36, H - 49, link, 18, AQUA, 700, anchor='end'))
    save(name, ''.join(b), W, H)


def stack():
    W, H = 1200, 262
    cols = [('앱 · 워치', ['Flutter · Dart', 'Riverpod', 'Kotlin', 'Compose for Wear OS']),
            ('서버 · DB', ['Spring Boot · JWT', 'PostgreSQL · MySQL', 'Node.js · Express', 'Django']),
            ('웹 · 연동', ['React', 'FCM', 'RevenueCat · AdMob', 'Gemini API']),
            ('운영 · 도구', ['AWS EC2 · S3', 'adb 로그 분석', 'Git', 'Claude Code'])]
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>']
    cw = (W - 72) / 4
    for i, (lab, items) in enumerate(cols):
        x = 44 + i * cw
        if i:
            b.append(f'<line x1="{x - 22:.1f}" y1="40" x2="{x - 22:.1f}" y2="{H - 40}" stroke="{LINE}" stroke-width="1.5"/>')
        b.append(t(x, 62, lab, 19, AQUA, 700))
        for j, it in enumerate(items):
            b.append(t(x, 108 + j * 37, it, 23, INK if j == 0 else SUB, 700 if j == 0 else 400, spacing=-0.4))
    save('stack.svg', ''.join(b), W, H)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    header()
    button('btn-appstore.svg', 'App Store', hot=True)
    button('btn-play.svg', 'Google Play', hot=True)
    button('btn-notion.svg', '포트폴리오')
    button('btn-mail.svg', '이메일')
    watch()
    stack()
    card('p-sign.svg', '2024.08 — 12 · 6인 팀 졸업작품', '수어 번역 안경',
         '수어를 글자와 음성으로 바꾸는 웨어러블 장치',
         ['인식 결과를 보여 주고 읽어 주는 Android 앱', 'AI 활용 우수사례 경진대회 은상'],
         ['Android', 'TTS'], '포트폴리오 →')
    card('p-stock.svg', '2025.08 — 10 · 6인 팀', '주가 이슈 트래커',
         '뉴스와 시세를 모아 급등락 종목을 분석',
         ['뉴스 감성 분석 · 키워드 추출', 'Gemini 분석 결과를 JSON으로 만드는 모듈'],
         ['Python', 'Gemini API'], '코드 →')
    card('p-safety.svg', '2025.11 — 12 · 팀 프로젝트', '안전 진단 관리 시스템',
         '전동휠체어 충전기 점검 관리 시스템',
         ['점검기관 · 점검항목 담당, 점검일지 공동 개발', '요구사항 · 테이블 정의서 작성 주도'],
         ['OutSystems'], '포트폴리오 →')
    card('p-scenee.svg', '2025.05 — 06 · 3인 팀', 'Scenee',
         '작품을 찾고 리뷰를 남기는 OTT 웹사이트',
         ['1시간 뒤 만료되는 1회용 토큰으로', '비밀번호 재설정, bcrypt로 비밀번호 저장'],
         ['Node.js', 'MariaDB'], '코드 →')
    print('ok')
