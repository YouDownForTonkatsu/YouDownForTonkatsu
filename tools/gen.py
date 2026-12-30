"""README용 SVG(배너 · 기술 배지 · 프로젝트 카드) 생성기.

글꼴(Pretendard, JetBrains Mono)을 쓰인 글자만 잘라 SVG 안에 넣기 때문에
보는 사람 컴퓨터에 글꼴이 없어도 똑같이 보입니다.

실행: pip install fonttools brotli && python tools/gen.py
"""
import base64
import io
import os
import re
from html import escape

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'assets')
FONTS = os.path.join(os.path.dirname(__file__), 'fonts')
ICONS = os.path.join(os.path.dirname(__file__), 'icons')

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

PAPER, INK, SUB, SKY = '#F7F9FB', '#16202A', '#52636F', '#8FD0F7'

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


def save(name, body, W, H, r=18):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<style>{font_css()}</style>'
           f'<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="{r}"/></clipPath></defs>'
           f'<g clip-path="url(#r)">{body}</g></svg>')
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(svg)
    _used.clear()


def banner():
    W, H = 1200, 380
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
         f'<path d="M0 0H{W}V{H}Z" fill="{SKY}"/>',
         t(W / 2, 214, '이용범', 150, INK, 800, anchor='middle', spacing=-6),
         t(W / 2, 278, 'Flutter · Android Developer', 32, INK, 500, anchor='middle', spacing=-0.5)]
    save('banner', ''.join(b), W, H)


def badge(name, label, color, icon, fg='#FFFFFF'):
    with open(os.path.join(ICONS, icon + '.svg'), encoding='utf-8') as f:
        path = re.search(r'<path d="([^"]+)"', f.read()).group(1)
    size, H = 14, 30
    W = round(34 + measure(label, size, 'sans', 700) + 11)
    save(name, f'<rect width="{W}" height="{H}" fill="{color}"/>'
         f'<path transform="translate(10 7) scale(.6667)" d="{path}" fill="{fg}"/>'
         + t(34, 20, label, size, fg, 700), W, H, r=4)


def card(name, period, title, desc, role):
    W, H = 600, 250
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="{PAPER}" stroke="#D5DEE5" stroke-width="2"/>',
         t(36, 56, period, 19, SUB, 500, spacing=-0.2),
         t(35, 108, title, 38, INK, 800, spacing=-1.2),
         t(36, 150, desc, 22, SUB, 500, spacing=-0.5),
         f'<rect x="36" y="181" width="5" height="30" fill="{SKY}"/>',
         t(54, 204, role, 22, INK, 700, spacing=-0.5)]
    save(name, ''.join(b), W, H)


BADGES = [
    ('flutter', 'Flutter', '#02569B', 'flutter'), ('dart', 'Dart', '#0175C2', 'dart'),
    ('kotlin', 'Kotlin', '#7F52FF', 'kotlin'), ('android', 'Android', '#3DDC84', 'android', '#16202A'),
    ('compose', 'Jetpack Compose', '#3367D6', 'jetpackcompose'),
    ('java', 'Java', '#C74634', 'openjdk'), ('spring', 'Spring Boot', '#6DB33F', 'springboot', '#16202A'),
    ('node', 'Node.js', '#5FA04E', 'nodedotjs', '#16202A'), ('express', 'Express', '#444C56', 'express'),
    ('python', 'Python', '#3776AB', 'python'), ('django', 'Django', '#0F5132', 'django'),
    ('postgresql', 'PostgreSQL', '#4169E1', 'postgresql'), ('mysql', 'MySQL', '#3E6E93', 'mysql'),
    ('mariadb', 'MariaDB', '#1F5F73', 'mariadb'),
    ('react', 'React', '#61DAFB', 'react', '#16202A'), ('javascript', 'JavaScript', '#F7DF1E', 'javascript', '#16202A'),
    ('firebase', 'Firebase', '#DD2C00', 'firebase'), ('gemini', 'Gemini API', '#7A5FA8', 'googlegemini'),
    ('aws', 'AWS', '#3B4A5E', 'amazonwebservices'), ('git', 'Git', '#D9362A', 'git'),
    ('claude', 'Claude Code', '#B85A3C', 'claude'),
    ('notion', 'Portfolio', '#444C56', 'notion'), ('gmail', 'Gmail', '#D93025', 'gmail'),
]

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    banner()
    for x in BADGES:
        badge('badge-' + x[0], *x[1:])
    card('p-swim', '2025.12 ~ 현재 · 2인 팀', 'Swimming Starter',
         '수영 인터벌 타이머 · 커뮤니티 앱', '관리자 웹 주 개발, 앱 · 서버 공동 개발')
    card('p-safety', '2025.11 ~ 12 · 팀 프로젝트', '안전 진단 관리 시스템',
         '전동휠체어 충전기 점검 관리', '점검기관 · 점검항목 담당, 점검일지 공동 개발')
    card('p-rpa', '미니프로젝트 2건', 'RPA 업무 자동화',
         '이미지 분석 메일, 판매실적 리포트 자동화', 'Brity RPA와 GPT API로 구현')
    card('p-stock', '2025.08 ~ 10 · 6인 팀', '주가 이슈 트래커',
         '뉴스와 시세로 급등락 종목 분석', '뉴스 감성 분석 · Gemini 분석 모듈 담당')
    card('p-scenee', '2025.05 ~ 06 · 3인 팀', 'Scenee',
         '작품을 찾고 리뷰를 남기는 OTT 웹', '1회용 토큰 비밀번호 재설정 담당')
    card('p-sign', '2024.08 ~ 12 · 6인 팀 졸업작품 · 경진대회 은상', '수어 번역 안경',
         '수어를 글자와 음성으로 바꾸는 안경', 'Android 앱 담당, 인식 · 하드웨어는 팀원')
    print('ok')
