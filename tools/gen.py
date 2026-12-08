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
    out, cx = [], x
    for it in items:
        cw = measure(it, size, 'mono', 500) + 24
        out.append(f'<rect x="{cx:.1f}" y="{y}" width="{cw:.1f}" height="28" rx="14" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
        out.append(t(cx + cw / 2, y + 18.5, it, size, SUB, 500, 'mono', 'middle'))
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


def header():
    W, H = 1200, 340
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    for y in (85, 170, 255):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{AQUA}" stroke-width="2" stroke-dasharray="16 12" opacity="0.08"/>')
    b.append(f'<g class="m"><rect x="64" y="292" width="64" height="5" rx="2.5" fill="{CORAL}"/></g>')
    b.append(t(64, 96, '이용범', 17, AQUA, 700, cls='f'))
    b.append(t(64 + measure('이용범', 17, 'sans', 700) + 14, 96, 'MOBILE DEVELOPER', 13, MUTED, 700, 'mono', spacing=2.5, cls='f'))
    b.append(t(60, 180, 'Lee Yongbeom', 78, INK, 800, spacing=-3, cls='f'))
    b.append(t(64, 228, '앱을 만들고, 출시하고, 숫자를 보며 고치는 개발자', 20, SUB, 400, spacing=-0.3, cls='f2'))
    px, py, pw, ph = 812, 70, 324, 190
    b.append(f'<g class="f2"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>')
    b.append(f'<circle cx="{px+28}" cy="{py+33}" r="4.5" fill="{CORAL}"><animate attributeName="opacity" values="1;.25;1" dur="2.2s" repeatCount="indefinite"/></circle>')
    b.append(t(px + 42, py + 38, 'NOW', 12, MUTED, 700, 'mono', spacing=2.5))
    b.append(t(px + 26, py + 82, 'Swimming Starter', 25, INK, 800, spacing=-0.6))
    b.append(t(px + 26, py + 110, '수영 훈련 앱 · 2인 팀 운영 중', 15, SUB, 400, spacing=-0.2))
    b.append(t(px + 26, py + 162, '127', 36, AQUA, 800, spacing=-1))
    b.append(t(px + 26 + measure('127', 36, 'sans', 800, -1) + 12, py + 161, '가입자 · App Store · Google Play', 13, MUTED, 500, spacing=-0.2))
    b.append('</g>')
    anim = ('.m{animation:m 7s ease-in-out infinite}@keyframes m{0%,100%{transform:translateX(0)}50%{transform:translateX(520px)}}'
            '.f{animation:f 1s ease-out both}.f2{animation:f 1s ease-out .25s both}'
            '@keyframes f{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}')
    save('header.svg', ''.join(b), W, H, anim)


def card(name, no, period, title, desc, roles, stack, link):
    W, H = 600, 330
    hot = no == '01'
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>',
         f'<rect x="0" y="0" width="{W}" height="3" fill="{CORAL if hot else AQUA}" opacity="{1 if hot else .5}"/>',
         t(36, 56, no, 13, CORAL, 700, 'mono', spacing=1),
         t(66, 56, period, 13.5, MUTED, 500, spacing=-0.1),
         t(35, 104, title, 29, INK, 800, spacing=-0.8)]
    b.append(t(36, 138, desc, 15.5, SUB, 400, spacing=-0.2))
    for i, r in enumerate(roles):
        y = 184 + i * 27
        b.append(f'<rect x="36" y="{y - 6}" width="9" height="2.5" rx="1.2" fill="{CORAL}"/>')
        b.append(t(54, y, r, 15, INK, 500, spacing=-0.2))
    b.append(chips(36, H - 60, stack))
    b.append(t(W - 36, H - 41, link, 12.5, AQUA, 700, 'mono', 'end', spacing=0.5))
    save(name, ''.join(b), W, H)


def stack():
    W, H = 1200, 196
    cols = [('MOBILE', ['Flutter · Dart', 'Riverpod', 'Android · Kotlin', 'Firebase · FCM']),
            ('BACKEND', ['Spring Boot · JWT', 'Node.js · Express', 'Django', 'PostgreSQL · MySQL']),
            ('WEB · AI', ['React', 'Python', 'Gemini API', 'OpenCV · MediaPipe']),
            ('INFRA · TOOLS', ['AWS EC2 · RDS · S3', 'Git', 'Brity RPA · OutSystems', 'Claude Code'])]
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>']
    cw = (W - 72) / 4
    for i, (lab, items) in enumerate(cols):
        x = 40 + i * cw
        if i:
            b.append(f'<line x1="{x - 20:.1f}" y1="36" x2="{x - 20:.1f}" y2="{H - 36}" stroke="{LINE}" stroke-width="1.5"/>')
        b.append(t(x, 52, lab, 12, AQUA, 700, 'mono', spacing=2.5))
        for j, it in enumerate(items):
            b.append(t(x, 88 + j * 27, it, 16, INK if j == 0 else SUB, 700 if j == 0 else 400, spacing=-0.2))
    save('stack.svg', ''.join(b), W, H)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    header()
    stack()
    card('p1.svg', '01', '2025.12 — NOW · 2인 팀', 'Swimming Starter',
         '수영 훈련 빌더 · 인터벌 타이머 · 커뮤니티 앱',
         ['Flutter 앱 · 관리자 웹 주 개발, API 서버 공동 개발', '정지 계정이 막히지 않던 보안 결함 수정'],
         ['Flutter', 'Spring Boot', 'React', 'AWS'], 'Google Play →')
    card('p2.svg', '02', '2025.08 — 10 · 6인 팀', '주가 이슈 트래커',
         '뉴스 · 시세 · 재무 데이터로 기간별 투자 판정',
         ['뉴스 감성 점수 · 핵심 키워드 추출', 'Gemini 프롬프트로 5개 기간 판정 생성'],
         ['Python', 'Gemini API', 'Naver API'], 'Repository →')
    card('p3.svg', '03', '2025 · 3인 팀', 'Scenee',
         'TMDB 데이터로 작품을 찾고 리뷰를 남기는 웹',
         ['아이디 찾기 · 비밀번호 재설정 메일 (1회용 토큰)', '공지사항 · 이벤트 게시판 백엔드'],
         ['Node.js', 'Express', 'MariaDB', 'React'], 'Repository →')
    card('p4.svg', '04', '2024 · 캡스톤 6인 팀', '수어 번역 안경',
         '손 관절을 인식해 수어를 음성 · 텍스트로',
         ['인식 결과를 보여 주는 Android 앱 개발', 'AI 활용 우수사례 경진대회 은상'],
         ['Android', 'OpenCV', 'MediaPipe', 'Raspberry Pi'], 'AWARD')
    print('ok')
