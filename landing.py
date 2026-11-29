"""Opening animation and animated "cover" landing page for the editorial theme.

Presentation only: pure HTML/CSS (assets/landing.css), no backend calls.
"""
from datetime import datetime
from pathlib import Path

import streamlit as st

STYLE_PATH = Path(__file__).parent / "assets" / "landing.css"

INTRO_SECONDS = 2.1   # how long page animations wait behind the opening curtain

SPLASH_HTML = (
    '<div class="splash" aria-hidden="true"><div class="splash-inner">'
    '<div class="splash-rule"></div>'
    '<div class="splash-mark">&#10086;&#xFE0E;</div>'
    '<div class="splash-title">PDF <em>Chatbot</em></div>'
    '<div class="splash-sub">A reader for your documents</div>'
    '<div class="splash-rule"></div>'
    "</div></div>"
)


def _letters(word: str, start: int) -> str:
    """Wrap each letter in a span so CSS can raise them one after another."""
    return "".join(f'<span class="ltr" style="--i:{start + i}">{ch}</span>' for i, ch in enumerate(word))


def _cover_html() -> str:
    today = datetime.now().strftime("%A, %d %B %Y")
    return (
        '<div class="cover">'
        f'<div class="cover-line"></div><div class="cover-date"><span>{today}</span><span>Vol. I</span></div>'
        '<div class="cover-line thin"></div>'
        f'<h1 class="cover-title" aria-label="PDF Chatbot">'
        f'<span class="w" aria-hidden="true">{_letters("PDF", 0)}</span> '
        f'<em class="w" aria-hidden="true">{_letters("Chatbot", 3)}</em></h1>'
        '<div class="cover-orn"><span class="r"></span><span class="f">&#10086;&#xFE0E;</span><span class="r"></span></div>'
        '<p class="cover-tag">Ask your documents anything. Answers are drawn from what you upload, '
        "with the pages cited.</p></div>"
    )


# The sample card is labelled "Example" so it can't be mistaken for a real answer.
FEATURES_HTML = (
    '<div class="specimen"><div class="spec-label">Example</div>'
    '<div class="spec-q">What were the main findings?</div>'
    '<div class="spec-lines"><i></i><i></i><i></i></div>'
    '<div class="spec-note"><b>1</b> report.pdf <span>p. 4</span></div></div>'
    '<div class="features">'
    '<div class="feature" style="--n:0"><div class="num">I</div><h3>Upload</h3>'
    "<p>Add one or more PDFs to your library.</p></div>"
    '<div class="feature" style="--n:1"><div class="num">II</div><h3>Ask</h3>'
    "<p>Put your question in plain words.</p></div>"
    '<div class="feature" style="--n:2"><div class="num">III</div><h3>Verify</h3>'
    "<p>Check the cited pages and read the passages.</p></div>"
    "</div>"
)


def render(on_enter) -> None:
    """Draw the landing page. `on_enter` runs when the reader button is clicked."""
    first_visit = not st.session_state.get("intro_done", False)
    if first_visit:
        st.session_state.intro_done = True
        st.session_state.landing_delay = INTRO_SECONDS
    delay = st.session_state.get("landing_delay", 0.1)

    st.markdown(
        f"<style>:root{{--d:{delay}s}}{STYLE_PATH.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )
    # Always occupy the same slot, so later reruns don't shift (and replay) the page below.
    splash_slot = st.empty()
    if first_visit:
        splash_slot.markdown(SPLASH_HTML, unsafe_allow_html=True)

    st.markdown(_cover_html(), unsafe_allow_html=True)
    _, middle, _ = st.columns([1, 1.4, 1])
    with middle:
        st.button("Open the reader  →", key="enter_btn", on_click=on_enter, width="stretch")
    st.markdown(FEATURES_HTML, unsafe_allow_html=True)
