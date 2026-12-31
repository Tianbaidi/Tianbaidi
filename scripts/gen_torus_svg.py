import math
import html
import os

OUT_DIR = "assets"
os.makedirs(OUT_DIR, exist_ok=True)

N_FRAMES = 28
COLS = 52
ROWS = 17
CHARS = " .:-=+*#%@"


def render_torus_frame(A, B):
    """Render a 3D torus (T^2) to ASCII rows using z-buffer & Lambert shading."""
    output = [[" " for _ in range(COLS)] for _ in range(ROWS)]
    zbuffer = [[-1e9 for _ in range(COLS)] for _ in range(ROWS)]

    R1 = 1.0
    R2 = 2.05
    K2 = 5.6
    K1_x = 32.0
    K1_y = 15.5

    cosA, sinA = math.cos(A), math.sin(A)
    cosB, sinB = math.cos(B), math.sin(B)

    theta = 0.0
    while theta < 2 * math.pi:
        costheta, sintheta = math.cos(theta), math.sin(theta)
        phi = 0.0
        while phi < 2 * math.pi:
            cosphi, sinphi = math.cos(phi), math.sin(phi)

            circlex = R2 + R1 * costheta
            circley = R1 * sintheta

            x = circlex * (cosB * cosphi + sinA * sinB * sinphi) - circley * cosA * sinB
            y = circlex * (sinB * cosphi - sinA * cosB * sinphi) + circley * cosA * cosB
            z = K2 + cosA * circlex * sinphi + circley * sinA
            ooz = 1.0 / z

            xp = int(COLS / 2 + K1_x * ooz * x)
            yp = int(ROWS / 2 - K1_y * ooz * y)

            L = (
                cosphi * costheta * sinB
                - cosA * costheta * sinphi
                - sinA * sintheta
                + cosB * (cosA * sintheta - costheta * sinA * sinphi)
            )

            if 0 <= xp < COLS and 0 <= yp < ROWS:
                if ooz > zbuffer[yp][xp]:
                    zbuffer[yp][xp] = ooz
                    idx = int((L + 0.35) / 1.75 * (len(CHARS) - 1))
                    idx = max(1, min(len(CHARS) - 1, idx))
                    output[yp][xp] = CHARS[idx]

            phi += 0.025
        theta += 0.045

    return ["".join(row).rstrip() for row in output]


def build_svg(theme="dark"):
    if theme == "dark":
        card_bg = "#0d1117"
        border = "#30363d"
        header_bg = "#161b22"
        fg = "#c9d1d9"
        fg_bright = "#f0f6fc"
        fg_muted = "#8b949e"
        prompt = "#58a6ff"
        cmd = "#e6edf3"
        ok_color = "#3fb950"
        warn_color = "#d29922"
        accent = "#79c0ff"
        torus_color = "#a5d6ff"
        online_color = "#3fb950"
        bar_filled = "#58a6ff"
        bar_empty = "#30363d"
    else:
        card_bg = "#f6f8fa"
        border = "#d0d7de"
        header_bg = "#eaeef2"
        fg = "#24292f"
        fg_bright = "#1f2328"
        fg_muted = "#57606a"
        prompt = "#0969da"
        cmd = "#1f2328"
        ok_color = "#1a7f37"
        warn_color = "#9a6700"
        accent = "#0969da"
        torus_color = "#0550ae"
        online_color = "#1a7f37"
        bar_filled = "#0969da"
        bar_empty = "#d0d7de"

    width = 680
    height = 616
    duration = 3.4

    frames = []
    for k in range(N_FRAMES):
        t = 2 * math.pi * k / N_FRAMES
        A = 0.85 + 0.45 * math.sin(t)
        B = t
        frames.append(render_torus_frame(A, B))

    step_pct = 100.0 / N_FRAMES
    css_lines = [
        "text{font-family:'JetBrains Mono','Fira Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace;font-size:13.5px}",
        ".t{font-size:12.5px;font-weight:600;letter-spacing:.08em}",
        ".s{font-size:12px;font-weight:600;letter-spacing:.06em}",
        f".r{{font-size:13px;fill:{torus_color}}}",
        "@keyframes bk{0%,49%{opacity:1}50%,100%{opacity:0}}",
        ".c{animation:bk 1.1s steps(1,end) infinite}",
        "@keyframes pl{0%,100%{opacity:1}50%{opacity:.35}}",
        ".d{animation:pl 2.2s ease-in-out infinite}",
        ".f{opacity:0}",
    ]

    for k in range(N_FRAMES):
        start = k * step_pct
        end = (k + 1) * step_pct
        if k == 0:
            kf = f"@keyframes k{k}{{0%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}}}"
        elif k == N_FRAMES - 1:
            kf = f"@keyframes k{k}{{0%{{opacity:0}}{start:.2f}%,100%{{opacity:1}}}}"
        else:
            kf = f"@keyframes k{k}{{0%{{opacity:0}}{start:.2f}%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}}}"
        css_lines.append(kf)
        css_lines.append(f".f{k}{{animation:k{k} {duration:.2f}s steps(1,end) infinite}}")

    torus_y0 = 242
    torus_dy = 14.5
    torus_x = 136
    frame_groups = []
    for k, lines in enumerate(frames):
        tspans = []
        for i, line in enumerate(lines):
            if line:
                esc = html.escape(line).replace(" ", "&#160;")
                tspans.append(f'<tspan x="{torus_x}" y="{torus_y0 + i * torus_dy:.1f}">{esc}</tspan>')
        frame_groups.append(f'<text class="r f f{k}" xml:space="preserve">{"".join(tspans)}</text>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="TIANBAIDI OS terminal with rotating 3D ASCII torus T^2">
<style>{"".join(css_lines)}</style>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="{card_bg}" stroke="{border}" stroke-width="1.5"/>
<path d="M 13 1 H {width - 13} Q {width - 1} 1 {width - 1} 13 V 38 H 1 V 13 Q 1 1 13 1 Z" fill="{header_bg}"/>
<line x1="1" y1="38" x2="{width - 1}" y2="38" stroke="{border}" stroke-width="1"/>
<circle cx="22" cy="20" r="5" fill="#ff5f56" opacity="0.85"/>
<circle cx="40" cy="20" r="5" fill="#ffbd2e" opacity="0.85"/>
<circle cx="58" cy="20" r="5" fill="#27c93f" opacity="0.85"/>
<text x="82" y="24" class="t" fill="{fg_muted}">TIANBAIDI OS</text>
<circle cx="578" cy="19.5" r="4" fill="{online_color}" class="d"/>
<text x="589" y="24" class="s" fill="{online_color}">[ ONLINE ]</text>
<text x="24" y="68" xml:space="preserve"><tspan fill="{prompt}" font-weight="600">tianbaidi@world</tspan><tspan fill="{fg_muted}">:</tspan><tspan fill="{accent}">~</tspan><tspan fill="{fg_muted}">$ </tspan><tspan fill="{cmd}">whoami</tspan></text>
<text x="40" y="96" fill="{fg_bright}" font-weight="600">Zhan Yang / Tianbaidi</text>
<text x="40" y="117" fill="{fg}">mathematics · topology · geometry </text>
<text x="40" y="138" fill="{fg_muted}">hiking · photography</text>
<text x="40" y="166" xml:space="preserve"><tspan fill="{ok_color}" font-weight="600">[ OK ]</tspan><tspan fill="{fg}"> analysis   </tspan><tspan fill="{ok_color}" font-weight="600">[ OK ]</tspan><tspan fill="{fg}"> geometry   </tspan><tspan fill="{ok_color}" font-weight="600">[ OK ]</tspan><tspan fill="{fg}"> topology</tspan></text>
<text x="40" y="187" xml:space="preserve"><tspan fill="{warn_color}" font-weight="600">[ .. ]</tspan><tspan fill="{fg_muted}"> world</tspan></text>
<text x="24" y="218" xml:space="preserve"><tspan fill="{prompt}" font-weight="600">tianbaidi@world</tspan><tspan fill="{fg_muted}">:</tspan><tspan fill="{accent}">~</tspan><tspan fill="{fg_muted}">$ </tspan><tspan fill="{cmd}">./render --object T² --animate</tspan></text>
{chr(10).join(frame_groups)}
<text x="24" y="508" xml:space="preserve"><tspan fill="{prompt}" font-weight="600">tianbaidi@world</tspan><tspan fill="{fg_muted}">:</tspan><tspan fill="{accent}">~</tspan><tspan fill="{fg_muted}">$ </tspan><tspan fill="{cmd}">status</tspan></text>
<text x="40" y="530" fill="{fg}">exploring strange spaces...</text>
<text x="40" y="551" xml:space="preserve"><tspan fill="{fg}">connecting an isolated world...  </tspan><tspan fill="{bar_filled}">███████</tspan><tspan fill="{bar_empty}">░░░</tspan><tspan fill="{accent}" font-weight="600">  ∞</tspan></text>
<text x="40" y="572" xml:space="preserve"><tspan fill="{ok_color}">[log]</tspan><tspan fill="{fg_muted}"> camera ready; trail recorded</tspan></text>
<text x="24" y="594" xml:space="preserve"><tspan fill="{prompt}" font-weight="600">tianbaidi@world</tspan><tspan fill="{fg_muted}">:</tspan><tspan fill="{accent}">~</tspan><tspan fill="{fg_muted}">$ </tspan><tspan fill="{accent}" class="c">█</tspan></text>
</svg>
'''
    return svg


if __name__ == "__main__":
    for theme in ("dark", "light"):
        svg_str = build_svg(theme)
        path = os.path.join(OUT_DIR, f"tianbaidi-os-{theme}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg_str)
        print(f"Generated {path} ({len(svg_str)} bytes)")
