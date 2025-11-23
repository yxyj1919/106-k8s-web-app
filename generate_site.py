from __future__ import annotations

import html
from datetime import datetime
from pathlib import Path
from textwrap import dedent


SITE = {
    "title": "Static Site with Python",
    "tagline": "A single script that builds a polished static page—no frameworks required.",
    "intro": (
        "Edit the data in generate_site.py, run the script, and open dist/index.html. "
        "The content, styling, and layout are all produced with the Python standard library."
    ),
}

SECTIONS = [
    {
        "title": "Why this approach",
        "description": (
            "Keep everything local and repeatable. Update this data structure to rewrite the "
            "page without touching HTML by hand."
        ),
        "items": [
            {
                "title": "Zero extra dependencies",
                "description": "Uses only the Python standard library; great for air‑gapped or minimal setups.",
                "badge": "Lightweight",
                "meta": "Single file",
            },
            {
                "title": "Static-first workflow",
                "description": "Output lives in dist/ where it can be served by any static host or CDN.",
                "badge": "Static",
                "meta": "Cache friendly",
            },
            {
                "title": "Easy to extend",
                "description": "Tweak data, add sections, or redesign the CSS string to match your brand.",
                "badge": "Customizable",
                "meta": "Your content",
            },
        ],
    },
    {
        "title": "Suggested flow",
        "description": "Follow these steps whenever you refresh the site content.",
        "items": [
            {"title": "1) Update content", "description": "Adjust the SITE and SECTIONS data below."},
            {"title": "2) Regenerate", "description": "Run `python generate_site.py` to rebuild dist/."},
            {"title": "3) Preview & ship", "description": "Open dist/index.html locally or push dist/ to your host."},
        ],
    },
    {
        "title": "Contact",
        "description": "Drop a note or wire this into your CI to publish automatically.",
        "items": [
            {
                "title": "Say hi",
                "description": "Replace this mailto link with your address.",
                "action_text": "Email template",
                "href": "mailto:hello@example.com?subject=Static%20Site%20via%20Python",
            },
            {
                "title": "Docs",
                "description": "Document how teammates should edit content and regenerate the site.",
                "action_text": "Add your README",
                "href": "#",
            },
        ],
    },
]

STYLES = dedent(
    """
    :root {
        --bg: #0b1221;
        --panel: #0f172a;
        --muted: #9fb3c8;
        --text: #e6edf7;
        --accent: #5af0b0;
        --accent-2: #7ca2ff;
        --border: rgba(255, 255, 255, 0.08);
        --glow: 0 18px 80px rgba(90, 240, 176, 0.2);
        --radius: 18px;
        --font: "Space Grotesk", "DM Sans", "Inter", "Segoe UI", sans-serif;
    }

    * {
        box-sizing: border-box;
    }

    body {
        margin: 0;
        background: radial-gradient(circle at 20% 20%, rgba(124, 162, 255, 0.12), transparent 28%),
                    radial-gradient(circle at 80% 10%, rgba(90, 240, 176, 0.16), transparent 30%),
                    var(--bg);
        color: var(--text);
        font-family: var(--font);
        -webkit-font-smoothing: antialiased;
    }

    a {
        color: inherit;
        text-decoration: none;
    }

    header {
        padding: 56px 0 32px;
        position: relative;
        overflow: hidden;
    }

    header::after {
        content: "";
        position: absolute;
        inset: 0;
        background: radial-gradient(circle at 50% -20%, rgba(124, 162, 255, 0.14), transparent 45%);
        filter: blur(32px);
        z-index: 0;
        pointer-events: none;
    }

    .shell {
        width: min(1100px, 92vw);
        margin: 0 auto;
        position: relative;
        z-index: 1;
    }

    .hero {
        background: linear-gradient(135deg, rgba(90, 240, 176, 0.12), rgba(124, 162, 255, 0.14));
        border: 1px solid var(--border);
        box-shadow: var(--glow);
        padding: 28px;
        border-radius: var(--radius);
        position: relative;
        overflow: hidden;
    }

    .hero::before {
        content: "";
        position: absolute;
        width: 240px;
        height: 240px;
        background: radial-gradient(circle, rgba(90, 240, 176, 0.25), transparent 60%);
        top: -60px;
        right: -30px;
        filter: blur(30px);
        animation: float 12s ease-in-out infinite;
    }

    .hero h1 {
        margin: 0 0 12px;
        font-size: clamp(28px, 4vw, 40px);
        letter-spacing: -0.04em;
    }

    .hero p {
        margin: 0;
        color: var(--muted);
        font-size: 17px;
        line-height: 1.6;
        max-width: 820px;
    }

    main {
        padding: 10px 0 64px;
    }

    section + section {
        margin-top: 28px;
    }

    section header {
        padding: 0 0 8px;
    }

    section h2 {
        margin: 0 0 6px;
        font-size: 22px;
        letter-spacing: -0.02em;
    }

    section .description {
        margin: 0;
        color: var(--muted);
        line-height: 1.6;
    }

    .card-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
        gap: 16px;
        margin-top: 14px;
    }

    .card {
        padding: 18px;
        border-radius: var(--radius);
        background: linear-gradient(160deg, rgba(15, 23, 42, 0.86), rgba(15, 23, 42, 0.7));
        border: 1px solid var(--border);
        position: relative;
        overflow: hidden;
        transition: transform 200ms ease, border-color 200ms ease;
    }

    .card::after {
        content: "";
        position: absolute;
        inset: 0;
        background: radial-gradient(circle at 0% 0%, rgba(90, 240, 176, 0.12), transparent 40%);
        opacity: 0;
        transition: opacity 200ms ease;
    }

    .card:hover {
        transform: translateY(-2px);
        border-color: rgba(90, 240, 176, 0.4);
    }

    .card:hover::after {
        opacity: 1;
    }

    .pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 6px 12px;
        border-radius: 999px;
        background: rgba(90, 240, 176, 0.12);
        border: 1px solid rgba(90, 240, 176, 0.35);
        color: var(--text);
        font-weight: 600;
        font-size: 13px;
        letter-spacing: 0.01em;
    }

    .pill .dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: linear-gradient(135deg, var(--accent), var(--accent-2));
        display: inline-block;
    }

    .card h3 {
        margin: 12px 0 6px;
        font-size: 17px;
    }

    .card .meta {
        margin: 0;
        color: rgba(230, 237, 247, 0.8);
        font-size: 13px;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }

    .card p {
        margin: 8px 0 12px;
        color: var(--muted);
        line-height: 1.5;
    }

    .cta {
        display: inline-flex;
        gap: 6px;
        align-items: center;
        color: var(--text);
        font-weight: 600;
        padding: 8px 12px;
        border-radius: 12px;
        background: rgba(124, 162, 255, 0.12);
        border: 1px solid rgba(124, 162, 255, 0.25);
        transition: transform 150ms ease, border-color 150ms ease;
    }

    .cta:hover {
        transform: translateX(2px);
        border-color: rgba(90, 240, 176, 0.4);
    }

    footer {
        color: var(--muted);
        font-size: 13px;
        padding: 24px 0 32px;
        text-align: center;
    }

    @keyframes float {
        0%, 100% { transform: translate3d(0, 0, 0); }
        50% { transform: translate3d(-12px, 10px, 0); }
    }

    @media (max-width: 700px) {
        header { padding-top: 32px; }
        .hero { padding: 22px; }
    }

    @media (prefers-reduced-motion: reduce) {
        * { animation: none !important; transition: none !important; }
    }
    """
)


def escape(text: str) -> str:
    return html.escape(text, quote=True)


def render_card(item: dict) -> str:
    badge = (
        f'<span class="pill"><span class="dot"></span>{escape(item["badge"])}</span>'
        if item.get("badge")
        else ""
    )
    meta = f'<p class="meta">{escape(item["meta"])}</p>' if item.get("meta") else ""
    action = (
        f'<a class="cta" href="{escape(item["href"])}">{escape(item["action_text"])} →</a>'
        if item.get("href") and item.get("action_text")
        else ""
    )
    description = escape(item.get("description", ""))
    title = escape(item.get("title", ""))

    return dedent(
        f"""
        <article class="card">
            {badge}
            <h3>{title}</h3>
            {meta}
            <p>{description}</p>
            {action}
        </article>
        """
    ).strip()


def render_section(section: dict) -> str:
    cards = "\n".join(render_card(item) for item in section.get("items", []))
    description = escape(section.get("description", ""))
    title = escape(section.get("title", ""))

    return dedent(
        f"""
        <section>
            <header>
                <h2>{title}</h2>
                <p class="description">{description}</p>
            </header>
            <div class="card-grid">
                {cards}
            </div>
        </section>
        """
    ).strip()


def render_page() -> str:
    sections_html = "\n\n".join(render_section(section) for section in SECTIONS)
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    return dedent(
        f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8" />
            <meta name="viewport" content="width=device-width, initial-scale=1.0" />
            <title>{escape(SITE["title"])}</title>
            <meta name="description" content="Static site generated by Python." />
            <link rel="stylesheet" href="styles.css" />
        </head>
        <body>
            <header>
                <div class="shell hero">
                    <div class="pill"><span class="dot"></span>Python generated</div>
                    <h1>{escape(SITE["title"])}</h1>
                    <p>{escape(SITE["tagline"])}</p>
                    <p style="margin-top:12px;">{escape(SITE["intro"])}</p>
                </div>
            </header>
            <main class="shell">
                {sections_html}
            </main>
            <footer>
                Generated locally with Python · Updated {generated_at}
            </footer>
        </body>
        </html>
        """
    ).strip()


def build() -> None:
    dist = Path("dist")
    dist.mkdir(parents=True, exist_ok=True)
    (dist / "styles.css").write_text(STYLES, encoding="utf-8")
    (dist / "index.html").write_text(render_page(), encoding="utf-8")
    print("Wrote dist/index.html and dist/styles.css")


if __name__ == "__main__":
    build()
