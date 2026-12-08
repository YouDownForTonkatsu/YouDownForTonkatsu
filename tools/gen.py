"""Generates the SVG cards used in README.md. Run: python tools/gen.py"""
import json
import os
from html import escape

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'assets')
STATS = os.path.join(ROOT, 'data', 'stats.json')


def users():
    """가입자 수: data/stats.json (GitHub Actions가 매일 갱신)"""
    with open(STATS, encoding='utf-8') as f:
        return int(json.load(f)['totalUsers'])
BG, PANEL, INK, SUB, MUTED, AQUA, CORAL, LINE = '#0B1620', '#0F1E2B', '#EEF5F8', '#A9BFCB', '#5F7A89', '#4FD1E0', '#FF7A59', '#1E3242'
SANS = "font-family=\"Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', 'Segoe UI', sans-serif\""
MONO = "font-family=\"'JetBrains Mono', SFMono-Regular, Consolas, 'Liberation Mono', monospace\""


def w(text, size):
    """Rough text width: Hangul ~1em, others ~0.58em."""
    return sum(size if '가' <= c <= '힣' else size * 0.58 for c in text)


def t(x, y, s, size, fill, weight=400, mono=False, anchor='start', extra=''):
    fam = MONO if mono else SANS
    return f'<text x="{x}" y="{y}" {fam} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>'


def chips(x, y, items, size=15):
    out, cx = [], x
    for it in items:
        cw = w(it, size) + 22
        out.append(f'<rect x="{cx}" y="{y}" width="{cw:.0f}" height="30" rx="15" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
        out.append(t(cx + cw / 2, y + 20, it, size, SUB, 500, mono=True, anchor='middle'))
        cx += cw + 8
    return ''.join(out)


def save(name, body, W, H):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' \
          f'<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>' \
          f'<g clip-path="url(#r)">{body}</g></svg>'
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(svg)


def header():
    W, H = 1200, 340
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    for y in (85, 170, 255):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{AQUA}" stroke-width="2" stroke-dasharray="16 12" opacity="0.10"/>')
    b.append('<style>.m{animation:m 7s ease-in-out infinite}@keyframes m{0%,100%{transform:translateX(0)}50%{transform:translateX(520px)}}'
             '.f{animation:f 1s ease-out both}.f2{animation:f 1s ease-out .25s both}@keyframes f{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}</style>')
    b.append(f'<g class="m"><rect x="64" y="296" width="72" height="6" rx="3" fill="{CORAL}"/></g>')
    b.append(f'<g class="f">{t(64, 92, "이용범  ·  MOBILE DEVELOPER", 16, AQUA, 700, mono=True, extra="letter-spacing=\"2\"")}</g>')
    b.append(f'<g class="f">{t(60, 178, "Lee Yongbeom", 76, INK, 800, extra="letter-spacing=\"-2\"")}</g>')
    b.append(f'<g class="f2">{t(64, 228, "앱을 만들고, 출시하고, 숫자를 보며 고치는 개발자", 22, SUB)}</g>')
    # NOW panel
    px, py, pw, ph = 800, 64, 336, 196
    b.append(f'<g class="f2"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>')
    b.append(f'<circle cx="{px+28}" cy="{py+34}" r="5" fill="{CORAL}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>')
    b.append(t(px + 42, py + 39, 'NOW', 14, MUTED, 700, mono=True, extra='letter-spacing="2"'))
    b.append(t(px + 24, py + 84, 'Swimming Starter', 26, INK, 800))
    b.append(t(px + 24, py + 114, '수영 훈련 앱 · 2인 팀 운영 중', 16, SUB))
    n = f'{users():,}'
    b.append(t(px + 24, py + 164, n, 34, AQUA, 800))
    b.append(t(px + 24 + w(n, 34) + 14, py + 164, '가입자 · App Store · Google Play', 14, MUTED))
    b.append('</g>')
    save('header.svg', ''.join(b), W, H)


def card(name, no, period, title, desc, roles, stack, link_label):
    W, H = 600, 330
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>',
         f'<rect x="0" y="0" width="{W}" height="4" fill="{CORAL if no == "01" else AQUA}" opacity="{1 if no == "01" else .55}"/>',
         t(36, 56, no, 15, CORAL, 700, mono=True),
         t(76, 56, period, 15, MUTED, 500, mono=True),
         t(36, 104, title, 30, INK, 800, extra='letter-spacing="-0.5"')]
    for i, line in enumerate(desc):
        b.append(t(36, 140 + i * 24, line, 16, SUB))
    ry = 140 + len(desc) * 24 + 22
    for i, r in enumerate(roles):
        b.append(f'<rect x="36" y="{ry + i*26 - 11}" width="10" height="3" rx="1.5" fill="{CORAL}"/>')
        b.append(t(56, ry + i * 26 - 5, r, 15, INK, 500))
    b.append(chips(36, H - 58, stack, 13))
    b.append(t(W - 36, H - 38, link_label, 14, AQUA, 700, mono=True, anchor='end'))
    save(name, ''.join(b), W, H)


def stack():
    W, H = 1200, 200
    cols = [('MOBILE', ['Flutter · Dart', 'Riverpod', 'Android · Kotlin', 'Firebase · FCM']),
            ('BACKEND', ['Spring Boot · JWT', 'Node.js · Express', 'Django', 'PostgreSQL · MySQL']),
            ('WEB · AI', ['React', 'Python', 'Gemini API', 'OpenCV · MediaPipe']),
            ('INFRA · TOOLS', ['AWS EC2 · RDS · S3', 'Git', 'Brity RPA · OutSystems', 'Claude Code'])]
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>']
    cw = (W - 72) / 4
    for i, (lab, items) in enumerate(cols):
        x = 36 + i * cw
        if i:
            b.append(f'<line x1="{x - 18}" y1="36" x2="{x - 18}" y2="{H - 36}" stroke="{LINE}" stroke-width="1.5"/>')
        b.append(t(x, 52, lab, 13, AQUA, 700, mono=True, extra='letter-spacing="2"'))
        for j, it in enumerate(items):
            b.append(t(x, 88 + j * 28, it, 17, INK if j == 0 else SUB, 600 if j == 0 else 400))
    save('stack.svg', ''.join(b), W, H)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    header()
    stack()
    card('p1.svg', '01', '2025.12 — NOW · 2인 팀', 'Swimming Starter',
         ['수영 훈련 빌더 · 인터벌 타이머 · 커뮤니티 앱'],
         ['Flutter 앱 · 관리자 웹 주 개발, API 서버 공동 개발', '정지 계정이 막히지 않던 보안 결함 수정'],
         ['Flutter', 'Spring Boot', 'React', 'AWS'], 'Google Play →')
    card('p2.svg', '02', '2025.08 — 10 · 6인 팀', '주가 이슈 트래커',
         ['뉴스 · 시세 · 재무 데이터로 기간별 투자 판정'],
         ['뉴스 감성 점수 · 핵심 키워드 추출', 'Gemini 프롬프트로 5개 기간 판정 생성'],
         ['Python', 'Gemini API', 'Naver API'], 'Repository →')
    card('p3.svg', '03', '2025 · 3인 팀', 'Scenee',
         ['TMDB 데이터로 작품을 찾고 리뷰를 남기는 웹'],
         ['아이디 찾기 · 비밀번호 재설정 메일 (1회용 토큰)', '공지사항 · 이벤트 게시판 백엔드'],
         ['Node.js', 'Express', 'MariaDB', 'React'], 'Repository →')
    card('p4.svg', '04', '2024 · 캡스톤 6인 팀', '수어 번역 안경',
         ['손 관절을 인식해 수어를 음성 · 텍스트로'],
         ['인식 결과를 보여 주는 Android 앱 개발', 'AI 활용 우수사례 경진대회 은상'],
         ['Android', 'OpenCV', 'MediaPipe', 'Raspberry Pi'], 'Award 🏆')
    print('ok')
