"""Reusable building blocks for the interior: icons, grids, boards, figures."""

LEAF_PATH = ("M12 1 L13.7 5.3 L16.4 4 L15.5 8.7 L19.6 6.8 L18.7 9.7 L22.6 10.3 L19.1 13.3 L20.2 15.2 "
             "L14.5 14.7 L13.1 17.4 L12.6 23 L11.4 23 L10.9 17.4 L9.5 14.7 L3.8 15.2 L4.9 13.3 L1.4 10.3 "
             "L5.3 9.7 L4.4 6.8 L8.5 8.7 L7.6 4 L10.3 5.3 Z")


def leaf(filled=True):
    style = 'fill="#1c1a19"' if filled else 'fill="none" stroke="#1c1a19" stroke-width="1.2"'
    return f'<svg viewBox="0 0 24 24"><path d="{LEAF_PATH}" {style}/></svg>'


def leaves(n, total=4):
    return "".join(leaf(i < n) for i in range(total))


ICONS = {
    "GRID": '<svg viewBox="0 0 24 24" fill="none" stroke="#1c1a19" stroke-width="1.6"><rect x="2" y="2" width="20" height="20"/>'
            '<path d="M8.7 2v20M15.3 2v20M2 8.7h20M2 15.3h20"/><path d="M4 4l3 3M7 4l-3 3" stroke-width="1.3"/>'
            '<circle cx="12" cy="12" r="1.8" fill="#1c1a19"/></svg>',
    "ALIBI": '<svg viewBox="0 0 24 24" fill="none" stroke="#1c1a19" stroke-width="1.6"><circle cx="12" cy="12" r="10"/>'
             '<path d="M12 6v6l4 2.5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2" stroke-width="1.2"/></svg>',
    "TIMELINE": '<svg viewBox="0 0 24 24" fill="none" stroke="#1c1a19" stroke-width="1.6"><path d="M1 12h22"/>'
                '<path d="M4 8v8M10 9v6M16 9v6M21 8v8" stroke-width="1.3"/><circle cx="13" cy="12" r="2.6" fill="#1c1a19"/></svg>',
    "MAP": '<svg viewBox="0 0 24 24" fill="none" stroke="#1c1a19" stroke-width="1.6"><path d="M12 22s7-7.2 7-12.5A7 7 0 0 0 5 9.5C5 14.8 12 22 12 22z"/>'
           '<circle cx="12" cy="9.5" r="2.6"/></svg>',
    "WITNESS": '<svg viewBox="0 0 24 24" fill="none" stroke="#1c1a19" stroke-width="1.6"><path d="M3 4h18v12H10l-5 4v-4H3z"/>'
               '<path d="M8 10h.01M12 10h.01M16 10h.01" stroke-width="2.6" stroke-linecap="round"/></svg>',
    "EVIDENCE": '<svg viewBox="0 0 24 24" fill="none" stroke="#1c1a19" stroke-width="1.6"><circle cx="10" cy="10" r="7"/>'
                '<path d="M15 15l7 7" stroke-width="2.4"/></svg>',
}


def case_header(num, title, season, place, dtype, diff, date_line):
    return f"""
<div class="case-head">
  <div class="case-no plaque"><small>Case</small>{num:02d}</div>
  <div class="case-title">{title}</div>
  <div class="case-meta">
    <div class="type">{ICONS[dtype]} {dtype.title() if dtype != 'GRID' else 'Logic Grid'}</div>
    <div class="leaves">Difficulty {leaves(diff)}</div>
  </div>
</div>
{brush(cls="brush head-brush")}
<div class="subrule"><span>{season}</span><span>{place}</span><span>{date_line}</span></div>"""


def cont_header(num, title, what):
    return f'<div class="cont-head"><span><b>Case {num:02d}</b> · {title}</span><span>{what}</span></div>'


def folio(n, text):
    return f'<div class="folio"><span>Murder in Tamsin Falls</span><span>{text}</span><span class="num">{n}</span></div>'


def logic_grid(main_label, main_items, col_cats):
    """Classic staircase logic grid.
    col_cats: list of (label, items). Row groups: main, then col cats reversed (except first)."""
    n = len(main_items)
    row_groups = [(main_label, main_items, len(col_cats))]
    for k in range(len(col_cats) - 1, 0, -1):
        row_groups.append((col_cats[k][0], col_cats[k][1], k))
    h = ['<table class="lgrid">']
    h.append('<tr><th class="void"></th><th class="void"></th>' +
             "".join(f'<th class="cat" colspan="{n}">{lab}</th>' for lab, _ in col_cats) + "</tr>")
    h.append('<tr><th class="void"></th><th class="void"></th>' +
             "".join(f'<th class="rot"><span>{it}</span></th>' for _, items in col_cats for it in items) + "</tr>")
    for gi, (lab, items, ncols) in enumerate(row_groups):
        for ri, it in enumerate(items):
            row = "<tr>"
            if ri == 0:
                row += f'<th class="side cat" rowspan="{n}">{lab}</th>'
            row += f"<th>{it}</th>"
            for cg in range(ncols):
                for ci in range(n):
                    cls = []
                    if ci == 0: cls.append("blk-l")
                    if ci == n - 1: cls.append("blk-r")
                    if ri == 0: cls.append("blk-t")
                    if ri == n - 1: cls.append("blk-b")
                    row += f'<td class="{" ".join(cls)}"></td>'
            row += "</tr>"
            h.append(row)
    h.append("</table>")
    return "\n".join(h)


def timeline_svg(rows, start="7:30", end="10:30", width=640, row_h=34, label_w=96, label_every=15):
    """Writable time strip. Width is in SVG units; on an 8.5x11 page the figure is ~7.05 in wide,
    so 1 unit = 0.79 pt. Every label is >= 10.5 units (= 8.3 pt printed)."""
    def hm(s):
        a, b = map(int, s.split(":")); return a * 60 + b
    s, e = hm(start), hm(end)
    plot_w = width - label_w - 14
    px = lambda m: label_w + (m - s) * plot_w / (e - s)
    top = 34
    height = top + row_h * len(rows) + 4
    out = [f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" font-family="Work MH, sans-serif">']
    for i, r in enumerate(rows):
        y = top + i * row_h
        out.append(f'<text x="{label_w - 8}" y="{y + row_h / 2 + 5}" text-anchor="end" font-size="13" '
                   f'font-family="Playfair MH, serif" font-weight="700">{r}</text>')
    # minute ticks on the axis
    for m in range(s, e + 1):
        x = px(m)
        h = 4 if m % 5 else 7
        out.append(f'<line x1="{x:.2f}" y1="{top - h}" x2="{x:.2f}" y2="{top}" stroke="#1c1a19" stroke-width="0.6"/>')
    for m in range(s, e + 1, 5):
        x = px(m)
        if m % 60 == 0:
            sw, col = 1.6, "#1c1a19"
        elif m % 15 == 0:
            sw, col = 1.0, "#1c1a19"
        else:
            sw, col = 0.7, "#8d8782"
        out.append(f'<line x1="{x:.2f}" y1="{top}" x2="{x:.2f}" y2="{height - 4}" stroke="{col}" stroke-width="{sw}"/>')
        if m % label_every == 0:
            out.append(f'<text x="{x:.2f}" y="{top - 11}" text-anchor="middle" font-size="{12 if m % 60 == 0 else 10.5}" '
                       f'font-weight="{700 if m % 60 == 0 else 500}">{m // 60}:{m % 60:02d}</text>')
    for i in range(len(rows) + 1):
        y = top + i * row_h
        out.append(f'<line x1="{label_w}" y1="{y}" x2="{label_w + plot_w}" y2="{y}" stroke="#1c1a19" stroke-width="{1.4 if i in (0, len(rows)) else 0.75}"/>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ cover-matched ornaments
# The front cover uses laurel sprigs (either side of "IN"), a dry-brush stroke behind the title,
# framed plaques with scooped corners and widely spaced roman capitals. These are their B&W versions.

def sprig(flip=False, color="#1c1a19", cls="sprig"):
    """Laurel sprig pointing right (flip=True points left). viewBox 64 x 16."""
    parts = ['<path d="M1 8 H58" stroke="{c}" stroke-width="1.1" fill="none"/>']
    for x in (6, 16, 26, 36, 46):
        parts.append(f'<path d="M{x} 8 Q{x + 3} 1.5 {x + 10} 2 Q{x + 6} 5.5 {x} 8 Z" fill="{{c}}"/>')
        parts.append(f'<path d="M{x} 8 Q{x + 3} 14.5 {x + 10} 14 Q{x + 6} 10.5 {x} 8 Z" fill="{{c}}"/>')
    parts.append('<path d="M56 8 Q60 5 64 8 Q60 11 56 8 Z" fill="{c}"/>')
    body = "".join(parts).replace("{c}", color)
    tr = ' transform="scale(-1 1) translate(-64 0)"' if flip else ""
    return f'<svg class="{cls}" viewBox="0 0 64 16" xmlns="http://www.w3.org/2000/svg"><g{tr}>{body}</g></svg>'


def brush(color="#1c1a19", cls="brush"):
    """Dry-brush stroke, the cover's red swash in one ink. viewBox 400 x 24, stretches to any width."""
    return (f'<svg class="{cls}" viewBox="0 0 400 24" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg" fill="{color}">'
            '<path d="M3 13 C 40 8, 110 6.5, 190 7 C 270 7.5, 330 5, 397 8 L 394 11 C 360 12, 372 13.5, 330 14.5 '
            'C 260 16, 210 15, 150 16.5 C 90 18, 50 19.5, 8 18.5 C 4 17, 2 15, 3 13 Z"/>'
            '<path d="M14 20.5 C 60 20, 120 18.6, 180 18.2 L 178 19.4 C 120 20.2, 70 21.6, 16 22 Z"/>'
            '<path d="M210 5.2 C 260 4.4, 320 3.2, 380 4.4 L 376 5.4 C 320 4.8, 270 5.8, 212 6.2 Z"/>'
            '<path d="M340 15.5 C 360 15, 380 14.2, 392 13.6 L 390 14.8 C 372 15.6, 356 16.2, 342 16.6 Z"/>'
            '</svg>')


def sprig_pair(text, cls="sprig-line"):
    """Text flanked by two sprigs, as "~ IN ~" on the cover."""
    return f'<div class="{cls}">{sprig(True)}<span>{text}</span>{sprig()}</div>'


def simple_grid(row_label, rows, col_label, cols, cell="0.36in"):
    """One-category elimination grid (people x positions), same look as the logic grids."""
    h = [f'<table class="lgrid"><tr><th class="void"></th><th class="void"></th><th class="cat" colspan="{len(cols)}">{col_label}</th></tr>']
    h.append('<tr><th class="void"></th><th class="void"></th>' +
             "".join(f'<th style="text-align:center;padding:0 0 3pt;font-weight:600">{c}</th>' for c in cols) + "</tr>")
    for i, r in enumerate(rows):
        row = f'<tr>{"<th class=\"side cat\" rowspan=\"%d\">%s</th>" % (len(rows), row_label) if i == 0 else ""}<th>{r}</th>'
        for j in range(len(cols)):
            cls = ["blk-t"] if i == 0 else []
            if i == len(rows) - 1: cls.append("blk-b")
            if j == 0: cls.append("blk-l")
            if j == len(cols) - 1: cls.append("blk-r")
            row += f'<td class="{" ".join(cls)}" style="width:{cell};height:{cell}"></td>'
        h.append(row + "</tr>")
    return "\n".join(h) + "</table>"
