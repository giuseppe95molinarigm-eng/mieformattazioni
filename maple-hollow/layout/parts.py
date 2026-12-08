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
  <div class="case-no"><small>CASE</small>{num:02d}</div>
  <div class="case-title">{title}</div>
  <div class="case-meta">
    <div class="type">{ICONS[dtype]} {dtype.title() if dtype != 'GRID' else 'Logic Grid'}</div>
    <div class="leaves">Difficulty {leaves(diff)}</div>
  </div>
</div>
<div class="subrule"><span>{season}</span><span>{place}</span><span>{date_line}</span></div>"""


def cont_header(num, title, what):
    return f'<div class="cont-head"><span><b>Case {num:02d}</b> · {title}</span><span>{what}</span></div>'


def folio(n, text):
    return f'<div class="folio"><span>Murder in Maple Hollow</span><span>{text}</span><span class="num">{n}</span></div>'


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


def alibi_board(names, start_min, end_min, step=5, extra_rows=0):
    cols = list(range(start_min, end_min + 1, step))
    def lab(m):
        return f"{m // 60}:{m % 60:02d}"
    h = ['<table class="board"><tr><th></th>' +
         "".join(f'<th class="time">{lab(m)}</th>' for m in cols) + "</tr>"]
    for nm in names + [""] * extra_rows:
        h.append(f'<tr><td class="name">{nm}</td>' +
                 "".join(f'<td class="{"half" if m % 30 == 0 else ""}"></td>' for m in cols) + "</tr>")
    h.append("</table>")
    return "\n".join(h)


def timeline_svg(rows, start="7:30", end="10:30", width=700, row_h=34, label_w=118):
    def hm(s):
        a, b = map(int, s.split(":")); return a * 60 + b
    s, e = hm(start), hm(end)
    plot_w = width - label_w - 16
    px = lambda m: label_w + (m - s) * plot_w / (e - s)
    top = 26
    height = top + row_h * len(rows) + 4
    out = [f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" font-family="Work MH, sans-serif">']
    for i, r in enumerate(rows):
        y = top + i * row_h
        if i % 2 == 0:
            out.append(f'<rect x="{label_w}" y="{y}" width="{plot_w}" height="{row_h}" fill="#f2f1ef"/>')
        out.append(f'<text x="{label_w - 8}" y="{y + row_h / 2 + 4}" text-anchor="end" font-size="11" '
                   f'font-family="Playfair MH, serif" font-weight="700">{r}</text>')
    for m in range(s, e + 1, 5):
        x = px(m)
        if m % 60 == 0:
            sw, col = 1.4, "#1c1a19"
        elif m % 15 == 0:
            sw, col = 0.7, "#7d7772"
        else:
            sw, col = 0.35, "#b9b3ad"
        out.append(f'<line x1="{x:.1f}" y1="{top - (8 if m % 15 == 0 else 4)}" x2="{x:.1f}" y2="{height - 4}" stroke="{col}" stroke-width="{sw}"/>')
        if m % 15 == 0:
            out.append(f'<text x="{x:.1f}" y="{top - 11}" text-anchor="middle" font-size="{10 if m % 60 == 0 else 8}" '
                       f'font-weight="{700 if m % 60 == 0 else 400}">{m // 60}:{m % 60:02d}</text>')
    for i in range(len(rows) + 1):
        y = top + i * row_h
        out.append(f'<line x1="{label_w}" y1="{y}" x2="{label_w + plot_w}" y2="{y}" stroke="#1c1a19" stroke-width="{1.2 if i in (0, len(rows)) else 0.5}"/>')
    out.append("</svg>")
    return "\n".join(out)
