"""Opening animation and animated "cover" landing page for the editorial theme.

Presentation only: pure HTML/CSS (assets/landing.css), no backend calls.
The sample card is labelled as an example so it isn't taken for a real answer.
"""
from datetime import datetime
from pathlib import Path

import streamlit as st

from landing_art import CURVED_ARROW, SQUIGGLE, doodle

STYLE_PATH = Path(__file__).parent / "assets" / "landing.css"

INTRO_SECONDS = 2.5   # how long page animations wait behind the opening curtain

# Marginalia pinned to the left and right edges (hidden on narrow screens).
MARGINS_HTML = (
    '<div class="marginalia">'
    + doodle("book", "m-l1", 0) + doodle("star", "m-l2 small", 3) + doodle("quill", "m-l3 olive", 1)
    + doodle("cup", "m-l4", 4)
    + doodle("glass", "m-r1 olive", 2) + doodle("bulb", "m-r2", 5) + doodle("sheet", "m-r3", 1)
    + doodle("plane", "m-r4 olive", 3)
    + "</div>"
)

TICKER_WORDS = [
    "Research papers", "Annual reports", "Lecture notes", "Manuals", "Contracts",
    "Policies", "Case studies", "Handbooks", "Theses",
]


def _letters(word: str, start: int) -> str:
    """Wrap each letter in a span so CSS can raise them one after another."""
    return "".join(f'<span class="ltr" style="--i:{start + i}">{ch}</span>' for i, ch in enumerate(word))


def _splash_html() -> str:
    """Opening screen shown on every page load (styles live in assets/style.css)."""
    corners = (
        doodle("book", "s-tl", 0) + doodle("glass", "s-tr olive", 1)
        + doodle("quill", "s-bl olive", 2) + doodle("sheet", "s-br", 3)
    )
    # hardback lying open: two printed pages, five leaves turning, a ribbon and a few sparks
    lines = '<span class="ln"></span>'

    def face(side: str, picture: bool) -> str:
        """One side of a turning leaf: a page of text, some with a little printed plate."""
        body = lines * 3 + (f'<div class="plate"></div>{lines * 3}' if picture else lines * 7)
        return f'<div class="face {side}"><b>&#10086;&#xFE0E;</b>{body}</div>'

    # pictures alternate between fronts and backs, so you can watch each one travel with its page
    leaves = "".join(
        f'<div class="leaf" style="--n:{n}">{face("front", n % 2 == 0)}{face("back", n % 2 == 1)}</div>'
        for n in range(5)
    )
    sparks = "".join(f'<i class="spark" style="--n:{n}">&#10022;&#xFE0E;</i>' for n in range(6))
    book = (
        '<div class="tome"><div class="board"></div>'
        f'<div class="pg left"><span class="dropcap">A</span>{lines * 3}<div class="plate"></div>{lines * 3}<em>ii</em></div>'
        f'<div class="pg right"><span class="head">Chapter I</span>{lines * 10}<em>iii</em></div>'
        f'{leaves}<div class="ribbon"></div>{sparks}</div>'
    )

    def spread(side: str, folio: str, initial: str) -> str:
        """One of the two big pages that swing open at the end."""
        return (
            f'<div class="splash-half {side}"><div class="print">'
            '<div class="run">PDF Chatbot &middot; The reading issue</div>'
            f'<div class="big">{initial}</div>' + '<span class="ln"></span>' * 16 +
            f'<div class="folio">{folio}</div></div></div>'
        )
    status = "".join(
        f'<span style="--n:{n}">{text}</span>'
        for n, text in enumerate(["Gathering your pages", "Sharpening the quill", "Opening the reader"])
    )
    return (
        '<div class="splash" aria-hidden="true">'
        + spread("left", "iv", "&#10086;&#xFE0E;") + spread("right", "v", "Q") +
        f'<div class="splash-stage">{corners}<div class="splash-frame"></div>'
        f'<div class="splash-inner">{book}'
        f'<div class="splash-title"><span class="w">{_letters("PDF", 0)}</span> '
        f'<em class="w">{_letters("Chatbot", 3)}</em></div>'
        '<div class="splash-rule"></div>'
        '<div class="splash-sub">A reader for your documents</div>'
        f'<div class="splash-status">{status}</div>'
        "</div></div></div>"
    )


def _cover_html() -> str:
    today = datetime.now().strftime("%A, %d %B %Y")
    return (
        '<div class="cover">'
        f'<div class="cover-line"></div><div class="cover-date"><span>{today}</span>'
        '<span class="mid">The reading issue</span><span>Vol. I</span></div>'
        '<div class="cover-line thin"></div>'
        f'<h1 class="cover-title" aria-label="PDF Chatbot">'
        f'<span class="w" aria-hidden="true">{_letters("PDF", 0)}</span> '
        f'<em class="w" aria-hidden="true">{_letters("Chatbot", 3)}</em></h1>'
        '<div class="cover-orn"><span class="r"></span><span class="f">&#10086;&#xFE0E;</span><span class="r"></span></div>'
        f'<p class="cover-tag">Ask your documents <span class="marked">anything.{SQUIGGLE}</span> '
        "Answers are drawn from what you upload, with the pages cited.</p></div>"
    )


def _ticker_html() -> str:
    run = "".join(f"<span>{w}</span><b>&#10022;</b>" for w in TICKER_WORDS)
    # The run is repeated once so the scroll loops without a gap.
    return f'<div class="ticker" aria-label="Works with PDFs of many kinds"><div class="track">{run}{run}</div></div>'


def _section(kicker: str, title: str) -> str:
    return f'<div class="sec-head"><div class="kicker">{kicker}</div><div class="sec-title">{title}</div></div>'


def _body_html() -> str:
    example_card = (
        '<div class="specimen-wrap">'
        '<div class="specimen"><div class="spec-label">Example</div>'
        '<div class="spec-q">What were the main findings?</div>'
        '<div class="spec-lines"><i></i><i></i><i></i></div>'
        '<div class="spec-note"><b>1</b> report.pdf <span>p. 4</span></div></div>'
        '<div class="sticky">every answer shows<br>its pages!</div>'
        "</div>"
    )

    steps = [
        ("sheet", "Upload", "Add your PDFs. Their text is split into short passages."),
        ("glass", "Search", "Your question is matched against those passages."),
        ("quill", "Answer", "A language model writes a reply from what was found."),
        ("book", "Verify", "Cited pages are listed so you can check them."),
    ]
    flow = '<div class="flow">' + "".join(
        f'<div class="step" style="--n:{i}">{doodle(name, "inline", i)}'
        f'<div class="step-no">{i + 1}</div><div class="step-title">{title}</div><p>{text}</p></div>'
        for i, (name, title, text) in enumerate(steps)
    ) + "</div>"

    return (
        example_card
        + _ticker_html()
        + _section("How it works", "From a PDF to a <em>cited</em> answer")
        + flow
    )


def _enter_button(on_enter) -> None:
    _, middle, _ = st.columns([1, 1.4, 1])
    with middle:
        st.button("Open the reader  \u2192", key="enter_btn", on_click=on_enter, width="stretch")


def play_intro_once() -> None:
    """Opening curtain, once per page load (a reload starts a new session, so it plays again).

    Call on every run, before the page content: the slot must always exist so later
    reruns don't shift (and replay) what is below it. Its CSS is in assets/style.css.
    """
    first_run = not st.session_state.get("intro_done", False)
    slot = st.empty()
    if first_run:
        st.session_state.intro_done = True
        st.session_state.landing_delay = INTRO_SECONDS
        slot.markdown(_splash_html(), unsafe_allow_html=True)


def render(on_enter) -> None:
    """Draw the landing page. `on_enter` runs when the reader button is clicked."""
    delay = st.session_state.get("landing_delay", 0.1)

    st.markdown(
        # The stylesheet goes first: its @import is ignored if any rule precedes it.
        f"<style>{STYLE_PATH.read_text(encoding='utf-8')}:root{{--d:{delay}s}}</style>",
        unsafe_allow_html=True,
    )
    st.markdown(MARGINS_HTML, unsafe_allow_html=True)
    st.markdown(_cover_html(), unsafe_allow_html=True)
    st.markdown(f'<div class="nudge">start here {CURVED_ARROW}</div>', unsafe_allow_html=True)
    _enter_button(on_enter)
    st.markdown(_body_html(), unsafe_allow_html=True)
