# -*- coding: utf-8 -*-
"""제품 일러스트 생성기 (코드로 그린 그림, 실물 사진 아님).

    python illust.py   ->  parts/jetson-illust.svg, parts/demi-illust.svg, parts/glife-illust.svg

젯슨·Demi는 아이소메트릭 상자들을 앞뒤 순서대로 그리고, GLife는 장갑을 위에서 본 평면 그림으로 그린다.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1600, 1000
BG = '#e9eae4'
C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))


def shade(hex_, k):
    h = hex_.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    f = (lambda v: round(v * k)) if k < 1 else (lambda v: round(v + (255 - v) * (k - 1)))
    return '#%02x%02x%02x' % tuple(max(0, min(255, f(v))) for v in (r, g, b))


class Iso:
    def __init__(self, ox, oy, s):
        self.ox, self.oy, self.s = ox, oy, s
        self.items = []  # (depth, svg)

    def p(self, x, y, z):
        return (self.ox + (x - y) * C30 * self.s, self.oy + (x + y) * S30 * self.s - z * self.s)

    def pts(self, *ps):
        return ' '.join('%.1f,%.1f' % self.p(*q) for q in ps)

    def box(self, x, y, z, dx, dy, dz, color, opacity=1.0, top=None, stroke=None, extra=''):
        top = top or shade(color, 1.18)
        left = shade(color, 0.86)
        right = shade(color, 0.70)
        st = f' stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round"' if stroke else ''
        op = f' fill-opacity="{opacity}"' if opacity < 1 else ''
        g = [
            f'<polygon points="{self.pts((x, y + dy, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x, y + dy, z + dz))}" fill="{left}"{op}{st}/>',
            f'<polygon points="{self.pts((x + dx, y, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x + dx, y, z + dz))}" fill="{right}"{op}{st}/>',
            f'<polygon points="{self.pts((x, y, z + dz), (x + dx, y, z + dz), (x + dx, y + dy, z + dz), (x, y + dy, z + dz))}" fill="{top}"{op}{st}/>',
        ]
        self.items.append((x + dx + y + dy + z * 0.01, ''.join(g) + extra))

    def raw(self, depth, svg):
        self.items.append((depth, svg))

    def render(self):
        return ''.join(s for _, s in self.items)  # 넣은 순서대로 (뒤 -> 앞)


LABEL = {
    'jetson': '일러스트: 방열판과 팬이 달린 젯슨 오린 나노 보드가 공유기와 랜선으로 연결된 모습 (실물 사진 아님)',
    'demi': '일러스트: 나무 받침 위 분리수거 칸 세 개, 그 위 리니어 레일에 실린 투입구와 서보, 기둥 위 라즈베리파이 카메라 (실물 사진 아님)',
    'glife': '일러스트: 손등에 릴리패드 아두이노, 손가락마다 플렉스 센서, 전도성 실과 실리콘 고정점, 손목 IMU가 달린 장갑 (실물 사진 아님)',
}


def frame(body, defs=''):
    return (f'<svg class="illust" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="__LABEL__" '
            f'xmlns="http://www.w3.org/2000/svg"><defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%">'
            f'<feGaussianBlur stdDeviation="22"/></filter>{defs}</defs><rect width="{W}" height="{H}" fill="{BG}"/>{body}</svg>')


# ---------------- 젯슨 홈 서버 ----------------
def jetson():
    iso = Iso(860, 360, 4.4)
    sh = []
    # 바닥 그림자
    for (x, y, dx, dy) in [(0, 0, 100, 80), (-70, 40, 46, 70)]:
        pts = iso.pts((x - 4, y - 4, 0), (x + dx + 10, y - 4, 0), (x + dx + 10, y + dy + 10, 0), (x - 4, y + dy + 10, 0))
        sh.append(f'<polygon points="{pts}" fill="#5c6152" opacity=".28" filter="url(#sh)"/>')
    # 공유기 (뒤쪽)
    iso.box(-80, -10, 0, 46, 70, 10, '#f2f2ef', stroke='#c9cac3')
    for j, yy in enumerate((-4, 24, 52)):
        iso.box(-76, yy, 10, 3, 3, 34 - j * 2, '#e6e6e2', stroke='#c9cac3')
    for k in range(4):
        px, py = iso.p(-34, 2 + k * 12, 6)
        iso.raw(0, f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="#12b76a"/>')
    # 받침 다리 + 캐리어 보드
    for (x, y) in [(4, 4), (92, 4), (4, 72), (92, 72)]:
        iso.box(x, y, -4, 4, 4, 4, '#2a2d30')
    iso.box(0, 0, 0, 100, 80, 3, '#1d3b2a', stroke='#10241a')
    # 모듈 + 방열판 핀 + 팬
    iso.box(22, 14, 3, 60, 52, 6, '#2b2f33')
    for i in range(13):
        iso.box(24 + i * 4.4, 16, 9, 2.0, 48, 16, '#3a3f45', top='#5b6168')
    cx, cy = iso.p(52, 40, 25.5)
    iso.raw(0, f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{17 * iso.s * C30 * 1.15:.1f}" ry="{17 * iso.s * S30 * 1.15:.1f}" fill="#1a1c1e" opacity=".92"/>'
               f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{5 * iso.s * C30:.1f}" ry="{5 * iso.s * S30:.1f}" fill="#4a5058"/>')
    # 앞면 포트 (y=80 쪽, 보이는 면)
    iso.box(8, 80, 3, 14, 10, 12, '#c9ccd0', stroke='#8d9196')
    iso.box(26, 80, 3, 14, 10, 12, '#c9ccd0', stroke='#8d9196')
    iso.box(46, 80, 3, 16, 11, 11, '#d8dadc', stroke='#8d9196')
    iso.box(68, 80, 3, 8, 8, 6, '#202326')
    lx, ly = iso.p(86, 80, 4)
    iso.raw(0, f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="5" fill="#12b76a"/><circle cx="{lx:.1f}" cy="{ly:.1f}" r="13" fill="#12b76a" opacity=".25"/>')
    # 랜선: 공유기 앞 -> 젯슨 이더넷
    a = iso.p(-57, 60, 3)
    b = iso.p(54, 91, 8)
    iso.raw(0, f'<path d="M{a[0]:.1f},{a[1]:.1f} C{a[0] - 10:.1f},{a[1] + 150:.1f} {b[0] - 160:.1f},{b[1] + 120:.1f} {b[0]:.1f},{b[1]:.1f}" '
               f'fill="none" stroke="#2f6fd6" stroke-width="7" stroke-linecap="round"/>')
    return frame(''.join(sh) + iso.render())


# ---------------- Demi 분리수거통 ----------------
def demi():
    iso = Iso(700, 450, 3.3)
    sh = []
    pts = iso.pts((-6, -6, 0), (196, -6, 0), (196, 76, 0), (-6, 76, 0))
    sh.append(f'<polygon points="{pts}" fill="#5c6152" opacity=".28" filter="url(#sh)"/>')
    wood = '#c89a62'
    iso.box(0, 0, 0, 190, 70, 6, wood, stroke='#9c744a')                # 받침판
    iso.box(0, 30, 6, 6, 10, 120, wood, stroke='#9c744a')                # 뒤쪽 기둥 (통보다 먼저)
    bins = ['#2f6fd6', '#12a36b', '#8a8f96']
    for i, col in enumerate(bins):                                       # 칸 3개 (위가 열린 통)
        x = 12 + i * 60
        iso.box(x, 10, 6, 50, 50, 40, col, stroke=shade(col, .6))
        inner = iso.pts((x + 3, 13, 46), (x + 47, 13, 46), (x + 47, 57, 46), (x + 3, 57, 46))
        iso.raw(x + 50 + 60 + 47, f'<polygon points="{inner}" fill="{shade(col, .45)}"/>')
    iso.box(184, 30, 6, 6, 10, 120, wood, stroke='#9c744a')              # 앞쪽 기둥
    iso.box(0, 31, 120, 190, 8, 7, '#b9bdc2', stroke='#7d8288')          # 리니어 레일
    # 캐리지 + 투입구(아크릴) + 서보
    iso.box(76, 28, 105, 34, 14, 15, '#4a4f55')
    iso.box(70, 18, 70, 46, 34, 34, '#dfe9f2', opacity=.55, top='#f4f8fb', stroke='#9fb3c4')
    iso.box(118, 22, 76, 12, 10, 14, '#1f3f8f', stroke='#13285c')
    # 바닥 뚜껑 (살짝 열림)
    a, b = iso.p(70, 18, 70), iso.p(116, 18, 70)
    iso.raw(1000, f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {b[0] - 30:.1f},{b[1] + 70:.1f} {a[0] - 30:.1f},{a[1] + 70:.1f}" '
                  f'fill="#cfdbe6" fill-opacity=".75" stroke="#9fb3c4" stroke-width="1.2"/>')
    # 라즈베리파이 + 카메라 (오른쪽 기둥 위)
    iso.box(178, 22, 126, 26, 34, 4, '#1f7a3e', stroke='#0f4d25')
    iso.box(184, 28, 130, 10, 10, 3, '#c9ccd0')
    iso.box(172, 34, 116, 8, 8, 8, '#1a1c1e')
    lx, ly = iso.p(172, 38, 118)
    iso.raw(2000, f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="7" fill="#0b0c0d"/><circle cx="{lx - 2:.1f}" cy="{ly - 2:.1f}" r="2.5" fill="#7da7ff"/>')
    # 점퍼선 (파이 -> 서보)
    p1, p2 = iso.p(178, 30, 128), iso.p(130, 26, 84)
    for k, col in enumerate(('#e0473a', '#f2b632', '#3b82f6')):
        iso.raw(1990, f'<path d="M{p1[0]:.1f},{p1[1] + k * 4:.1f} C{p1[0] - 40:.1f},{p1[1] + 120:.1f} {p2[0] + 80:.1f},{p2[1] - 60:.1f} {p2[0]:.1f},{p2[1] + k * 3:.1f}" '
                       f'fill="none" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>')
    return frame(''.join(sh) + iso.render())


# ---------------- GLife 스마트글러브 ----------------
def glife():
    fab, fab2 = '#3a3e45', '#4a4f57'
    parts = []
    parts.append('<ellipse cx="820" cy="610" rx="420" ry="300" fill="#5c6152" opacity=".26" filter="url(#sh)"/>')
    g = []
    # 손목 커프
    g.append(f'<rect x="-150" y="220" width="300" height="190" rx="36" fill="{fab2}"/>')
    for k in range(7):
        g.append(f'<line x1="-140" y1="{240 + k * 24}" x2="140" y2="{240 + k * 24}" stroke="#565b63" stroke-width="3"/>')
    # 손바닥(손등)
    g.append(f'<rect x="-200" y="-170" width="400" height="430" rx="130" fill="{fab}"/>')
    fingers = [(-150, -160, 78, 250, -8), (-55, -175, 82, 300, -2), (40, -170, 82, 285, 3), (130, -150, 76, 230, 9)]
    for (fx, fy, fw, fl, rot) in fingers:
        g.append(f'<rect x="{fx - fw / 2}" y="{fy - fl}" width="{fw}" height="{fl + 40}" rx="{fw / 2}" fill="{fab}" transform="rotate({rot} {fx} {fy})"/>')
    g.append(f'<rect x="-40" y="-60" width="80" height="230" rx="40" fill="{fab}" transform="rotate(-52 -190 60) translate(-190 -10)"/>')
    # 플렉스 센서 + 전도성 실 + 실리콘 고정
    lily = (0, 20)
    bases = []
    for (fx, fy, fw, fl, rot) in fingers:
        sx, top = fx - 12, fy - fl + 30
        g.append(f'<g transform="rotate({rot} {fx} {fy})"><rect x="{sx}" y="{top}" width="24" height="{fl - 10}" rx="6" fill="#1b1d20"/>'
                 f'<rect x="{sx}" y="{fy + 4}" width="24" height="26" rx="4" fill="#c9ccd0"/></g>')
        a = math.radians(rot)
        bx = fx + (0) * math.cos(a) - (fy + 30 - fy) * math.sin(a)
        by = fy + (fy + 30 - fy) * math.cos(a)
        bases.append((bx, by))
    # 엄지 센서
    g.append('<g transform="rotate(-52 -190 60) translate(-190 -10)"><rect x="-12" y="-40" width="24" height="170" rx="6" fill="#1b1d20"/>'
             '<rect x="-12" y="130" width="24" height="24" rx="4" fill="#c9ccd0"/></g>')
    bases.append((-150, 120))
    for (bx, by) in bases:
        g.append(f'<path d="M{bx:.1f},{by:.1f} Q{(bx + lily[0]) / 2 + 20:.1f},{(by + lily[1]) / 2 + 30:.1f} {lily[0] + (bx - lily[0]) * .28:.1f},{lily[1] + (by - lily[1]) * .28:.1f}" '
                 'fill="none" stroke="#c7cbd1" stroke-width="3.5" stroke-dasharray="9 6" stroke-linecap="round"/>')
        g.append(f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="16" ry="11" fill="#ffffff" fill-opacity=".45" stroke="#ffffff" stroke-opacity=".8" stroke-width="2"/>')
    # 릴리패드 아두이노
    g.append(f'<circle cx="{lily[0]}" cy="{lily[1]}" r="86" fill="#6a2c9e" stroke="#4c1f73" stroke-width="3"/>')
    for k in range(14):
        a = 2 * math.pi * k / 14
        px, py = lily[0] + 72 * math.cos(a), lily[1] + 72 * math.sin(a)
        g.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="#d9dce0" stroke="#9ea3a9" stroke-width="1.5"/>')
    g.append(f'<rect x="{lily[0] - 26}" y="{lily[1] - 26}" width="52" height="52" rx="4" fill="#15161a" transform="rotate(45 {lily[0]} {lily[1]})"/>')
    # IMU (손목)
    g.append('<rect x="-48" y="262" width="96" height="70" rx="6" fill="#1f5fbf" stroke="#133b78" stroke-width="2"/>'
             '<rect x="-14" y="282" width="28" height="28" rx="2" fill="#15161a"/>')
    g.append('<path d="M0,262 Q-30,190 0,106" fill="none" stroke="#c7cbd1" stroke-width="3.5" stroke-dasharray="9 6"/>'
             '<ellipse cx="0" cy="262" rx="16" ry="11" fill="#ffffff" fill-opacity=".45" stroke="#ffffff" stroke-opacity=".8" stroke-width="2"/>')
    parts.append(f'<g transform="translate(800 560) rotate(-14) scale(1.02)">{"".join(g)}</g>')
    return frame(''.join(parts))


if __name__ == '__main__':
    for name, fn in (('jetson', jetson), ('demi', demi), ('glife', glife)):
        svg = fn().replace('id="sh"', f'id="sh-{name}"').replace('url(#sh)', f'url(#sh-{name})').replace('__LABEL__', LABEL[name])
        svg = svg.replace('<defs>', f'<title>{LABEL[name]}</title><defs>', 1)
        open(os.path.join(HERE, 'parts', f'{name}-illust.svg'), 'w', encoding='utf8').write(svg)
    print('parts/*-illust.svg 3개 생성')
