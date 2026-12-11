"""Page assembly shared by build.py and the case modules."""
from parts import cont_header, folio, sprig_pair
from plan import CASES, hint_page, sol_page

pages, roles = [], []


def page(body, n, folio_text, role=None):
    verso = (n % 2 == 0)
    body = body.replace('<div class="question">',
                        f'<div class="question"><div class="q-label">{sprig_pair("The Question")}</div>')
    body = body.replace('<div class="sol-head"><span class="n">', '<div class="sol-head"><span class="n plaque">')
    pages.append((n, f'<section class="page{" verso" if verso else ""}" data-n="{n}">{body}'
                     f'{folio(n, folio_text) if folio_text else ""}</section>'))
    if role:
        roles.append((role[0], role[1], n))


def notes_page(case_no, n, height="7.6in"):
    page(cont_header(case_no, dict((c[0], c[1]) for c in CASES)[case_no], "Case notes") +
         f'<div class="notes" style="height:{height}"></div>'
         f'<p class="small" style="text-align:center;margin-top:8pt"><b>Stuck?</b> Ask Mabel, page {hint_page(case_no)} · '
         f'<b>Solution:</b> page {sol_page(case_no)}</p>', n, f"Case {case_no} · Notes", (case_no, "notes"))
