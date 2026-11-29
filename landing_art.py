"""Hand-drawn style doodles for the landing page (inline SVG, drawn in by CSS)."""

# Each entry is a list of SVG path strings on a 100x100 canvas. Lines are intentionally
# a little uneven so they read as pen sketches rather than icons.
DOODLES = {
    "book": [
        "M50 28 C38 18 22 18 9 23 L10 76 C23 71 38 72 50 81",
        "M50 28 C62 17 78 18 91 23 L90 76 C77 71 62 72 50 81",
        "M50 28 L50 81",
        "M18 35 C26 32 34 33 41 37", "M18 47 C26 44 34 45 41 49", "M18 59 C26 56 34 57 41 61",
        "M59 37 C66 33 74 32 82 35", "M59 49 C66 45 74 44 82 47",
    ],
    "glass": [
        "M43 14 C61 13 73 27 72 43 C71 60 58 72 42 71 C26 70 14 58 15 42 C16 26 28 15 46 15",
        "M63 63 L88 89", "M68 60 L92 85",
        "M28 34 C31 28 36 25 42 25",
    ],
    "sheet": [
        "M22 10 L64 9 L82 28 L80 90 L21 91 Z", "M64 9 L63 29 L82 28",
        "M32 42 C46 40 58 43 70 41", "M32 54 C44 53 58 55 70 53", "M32 66 C45 64 52 67 61 65", "M32 78 L50 77",
    ],
    "quill": [
        "M16 90 C30 62 48 30 88 10 C84 42 66 66 34 72",
        "M16 90 L52 46", "M44 56 L66 54", "M54 44 L74 40", "M10 94 C26 92 38 96 54 92",
    ],
    "cup": [
        "M20 42 L66 42 L61 80 C58 88 30 88 26 80 Z", "M66 49 C84 46 85 68 63 69",
        "M12 90 C32 96 56 96 76 90", "M33 32 C27 24 40 20 34 10", "M50 32 C44 24 57 20 51 10",
    ],
    "bulb": [
        "M50 14 C33 14 24 28 27 42 C29 52 38 56 39 67 L61 67 C62 56 71 52 73 42 C76 28 67 14 50 14",
        "M40 75 L60 74", "M43 83 L57 82", "M44 52 L50 40 L56 52",
        "M10 38 L18 40", "M90 38 L82 40", "M20 12 L27 19", "M80 12 L73 19",
    ],
    "star": [
        "M50 10 C53 36 64 47 90 50 C64 53 53 64 50 90 C47 64 36 53 10 50 C36 47 47 36 50 10",
        "M80 14 L80 28", "M73 21 L87 21",
    ],
    "plane": [
        "M10 46 L90 12 L66 84 L46 60 Z", "M46 60 L90 12", "M46 60 L45 80 L56 70",
        "M6 88 C16 74 24 90 34 76",
    ],
}


def doodle(name: str, css_class: str, order: int = 0) -> str:
    """One doodle. `order` staggers when it starts drawing."""
    paths = "".join(f'<path pathLength="1" d="{d}"/>' for d in DOODLES[name])
    return (
        f'<span class="doodle {css_class}" style="--o:{order}" aria-hidden="true">'
        f'<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="2.2" '
        f'stroke-linecap="round" stroke-linejoin="round">{paths}</svg></span>'
    )


SQUIGGLE = (
    '<svg class="squiggle" viewBox="0 0 200 16" preserveAspectRatio="none" fill="none" stroke="currentColor" '
    'stroke-width="3" stroke-linecap="round" aria-hidden="true">'
    '<path pathLength="1" d="M3 10 C22 2 34 14 54 8 S88 2 106 9 S140 15 158 7 S186 4 197 9"/></svg>'
)

CURVED_ARROW = (
    '<svg class="arrow" viewBox="0 0 90 60" fill="none" stroke="currentColor" stroke-width="2.4" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path pathLength="1" d="M6 8 C42 2 72 14 74 46"/><path pathLength="1" d="M62 37 L74 49 L84 34"/></svg>'
)
