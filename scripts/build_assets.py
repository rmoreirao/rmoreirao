"""Generate bespoke self-hosted SVG assets for the rmoreirao/rmoreirao profile README.

Usage: python scripts/build_assets.py assets
Theme: Carbon Dark + Warm Coral & Sky Blue (original identity for Rodrigo Moreirao).
Zero external image dependencies; every SVG carries role="img", aria-label, and <title>.
"""
import pathlib
import sys
import textwrap
from xml.sax.saxutils import escape as esc

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
OUT.mkdir(parents=True, exist_ok=True)

# Palette — Carbon Dark + Warm Coral & Sky Blue
BG = "#0D1117"
CARD = "#131922"
CARD_INNER = "#171F2B"
BORDER = "#243041"
BORDER_HI = "#324258"
FG = "#F3F6FA"
MUTED = "#9BA7B8"
SUBTLE = "#6E7D91"

CORAL = "#FF6B57"
AMBER = "#F59E0B"
SKY = "#38BDF8"
EMERALD = "#34D399"

F = "Inter, 'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

SHARED_DEFS = f"""
  <defs>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CORAL}"/>
      <stop offset="0.52" stop-color="{AMBER}"/>
      <stop offset="1" stop-color="{SKY}"/>
    </linearGradient>
    <linearGradient id="coral-sky" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CORAL}"/>
      <stop offset="1" stop-color="{SKY}"/>
    </linearGradient>
    <linearGradient id="fade-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CORAL}" stop-opacity="0.85"/>
      <stop offset="0.45" stop-color="{SKY}" stop-opacity="0.45"/>
      <stop offset="1" stop-color="{BORDER}" stop-opacity="0.15"/>
    </linearGradient>
  </defs>"""


def write_svg(name, w, h, body, label):
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}">\n'
        f'  <title>{esc(label)}</title>{SHARED_DEFS}\n'
        f'{body}\n'
        f'</svg>\n'
    )
    (OUT / name).write_text(doc, encoding="utf-8")


def txt(x, y, s, size, fill=FG, weight=400, spacing=0, family=F, anchor="start", extra=""):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    ex = f" {extra}" if extra else ""
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}"{sp} text-anchor="{anchor}"{ex}>{esc(s)}</text>'
    )


def wrap_para(x, y, s, size, max_chars, fill=MUTED, lh=1.48, weight=400):
    lines = textwrap.wrap(s, width=max_chars)
    return "\n".join(
        txt(x, round(y + i * size * lh, 1), line, size, fill=fill, weight=weight)
        for i, line in enumerate(lines)
    )


def pill(x, y, label, accent, bg_opacity="0.12", stroke_opacity="0.45", size=11, pad_x=12, h=24, family=MONO):
    # Conservative width estimation so text never clips across OS fonts
    char_w = size * (0.64 if family == MONO else 0.58)
    w = int(len(label) * char_w + pad_x * 2)
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h // 2}" '
        f'fill="{accent}" fill-opacity="{bg_opacity}" stroke="{accent}" stroke-opacity="{stroke_opacity}" stroke-width="1"/>\n'
        + txt(x + w / 2, y + h / 2 + size * 0.35, label, size, fill=accent, weight=600, spacing=0.6, family=family, anchor="middle")
    ), w


def card_frame(w, h, accent, cid, inner, glow_x=None, glow_y=-10, glow_r=140):
    accent_fill = "url(#coral-sky)" if accent == "grad" else accent
    glow_color = CORAL if accent == "grad" else accent
    # Soft feathered radial glow in upper-right corner (no hard circle edge)
    return f"""  <defs>
    <clipPath id="{cid}"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="14"/></clipPath>
    <radialGradient id="rg-{cid}" cx="0.92" cy="0.06" r="0.62">
      <stop offset="0" stop-color="{glow_color}" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="{glow_color}" stop-opacity="0.06"/>
      <stop offset="1" stop-color="{glow_color}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>
  <g clip-path="url(#{cid})">
    <rect width="{w}" height="{h}" fill="url(#rg-{cid})"/>
    <rect width="{w}" height="4" fill="{accent_fill}"/>
  </g>
{inner}"""


# ==============================================================================
# 1. HERO BANNER (1200 x 440)
# ==============================================================================
W, H = 1200, 440

# Right-side architectural workflow DAG + collaboration cluster motif
# Kept strictly inside x=[800..1152], y=[64..376] so zero overlap with hero copy
dag_paths = [
    ("M 856 128 L 938 128 L 966 156 L 966 196", CORAL, "0.55"),
    ("M 1102 114 L 1028 114 L 998 144 L 998 196", SKY, "0.60"),
    ("M 856 310 L 930 310 L 966 274 L 966 244", AMBER, "0.55"),
    ("M 1102 322 L 1032 322 L 998 288 L 998 244", SKY, "0.50"),
    ("M 856 128 L 844 218 L 856 310", BORDER_HI, "0.85"),
    ("M 1102 114 L 1114 218 L 1102 322", BORDER_HI, "0.85"),
    ("M 982 220 L 1114 218", CORAL, "0.35"),
    ("M 844 218 L 982 220", SKY, "0.35"),
]
dag_svg = "\n".join(
    f'    <path d="{d}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    for d, c, op in dag_paths
)

# Orbiting architectural module nodes around a glowing collaboration hub
dag_nodes = [
    (856, 128, CORAL, "DEVELOPMENT", "middle", -22),
    (1102, 114, SKY, "CLOUD", "middle", -22),
    (856, 310, AMBER, "AI", "middle", 32),
    (1102, 322, EMERALD, "PLATFORM", "middle", 32),
    (844, 218, MUTED, "", "middle", 0),
    (1114, 218, MUTED, "", "middle", 0),
]
node_elems = []
for i, (nx, ny, col, lbl, anc, dy) in enumerate(dag_nodes):
    if lbl:
        node_elems.append(f'    <circle class="pulse p{i % 3}" cx="{nx}" cy="{ny}" r="11" fill="{col}"/>')
        node_elems.append(f'    <circle cx="{nx}" cy="{ny}" r="11" fill="{CARD}" stroke="{col}" stroke-width="2.2"/>')
        node_elems.append(f'    <circle cx="{nx}" cy="{ny}" r="4" fill="{col}"/>')
        node_elems.append("    " + txt(nx, ny + dy, lbl, 10, fill=MUTED, weight=700, spacing=1.8, family=MONO, anchor=anc))
    else:
        node_elems.append(f'    <circle cx="{nx}" cy="{ny}" r="5.5" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1.8"/>')

# Central hub node ("AI + PEOPLE" core)
hub_svg = f"""    <circle class="pulse p0" cx="982" cy="220" r="24" fill="{CORAL}"/>
    <circle cx="982" cy="220" r="36" fill="none" stroke="url(#coral-sky)" stroke-opacity="0.32" stroke-width="1.2" stroke-dasharray="4 4"/>
    <circle cx="982" cy="220" r="22" fill="{CARD_INNER}" stroke="url(#coral-sky)" stroke-width="2.4"/>
    <circle cx="982" cy="220" r="8" fill="{CORAL}"/>
    {txt(982, 272, "BUILD TOGETHER", 10, fill=FG, weight=700, spacing=2.0, family=MONO, anchor="middle")}"""

banner_body = f"""  <style>
    .pulse {{ animation: pulse 4.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .p1 {{ animation-delay: 1.6s; }}
    .p2 {{ animation-delay: 3.2s; }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 0.35; transform: scale(1); }}
      50% {{ opacity: 0; transform: scale(2.6); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .pulse {{ animation: none; opacity: 0; }}
    }}
  </style>
  <defs>
    <radialGradient id="glow-coral" cx="0.82" cy="0.24" r="0.46">
      <stop offset="0" stop-color="{CORAL}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{CORAL}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-sky" cx="0.90" cy="0.88" r="0.52">
      <stop offset="0" stop-color="{SKY}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{SKY}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-warm" cx="0.16" cy="0.12" r="0.45">
      <stop offset="0" stop-color="{AMBER}" stop-opacity="0.09"/>
      <stop offset="1" stop-color="{AMBER}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.1" fill="{FG}" fill-opacity="0.07"/>
    </pattern>
    <clipPath id="hero-frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  </defs>
  <g clip-path="url(#hero-frame)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect width="{W}" height="{H}" fill="url(#glow-coral)"/>
    <rect width="{W}" height="{H}" fill="url(#glow-sky)"/>
    <rect width="{W}" height="{H}" fill="url(#glow-warm)"/>
    <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="20" fill="none" stroke="{BORDER}" stroke-width="1.5"/>

    <!-- Architectural workflow DAG motif -->
{dag_svg}
{chr(10).join(node_elems)}
{hub_svg}

    <!-- Eyebrow badge -->
    <rect x="68" y="60" width="336" height="32" rx="16" fill="{CORAL}" fill-opacity="0.10" stroke="{CORAL}" stroke-opacity="0.48" stroke-width="1"/>
    <circle cx="86" cy="76" r="4" fill="{CORAL}"/>
    {txt(100, 80.5, "AMSTERDAM  ·  BUILDING IN PUBLIC", 12, fill=CORAL, weight=700, spacing=2.0, family=MONO)}

    <!-- Name -->
    {txt(66, 174, "Rodrigo Moreirao", 76, fill=FG, weight=800, spacing=-2.2)}

    <!-- Tagline -->
    <text x="68" y="232" fill="{FG}" font-family="{F}" font-size="27" font-weight="600" letter-spacing="-0.3">Solving complex problems <tspan fill="{CORAL}" font-weight="800">together</tspan> with people.</text>

    <!-- Gradient divider -->
    <rect x="68" y="264" width="132" height="4" rx="2" fill="url(#accent)"/>

    <!-- Subtitle -->
    {txt(68, 314, "20+ years in Software Development, Cloud Architecture & AI", 21, fill=FG, weight=500)}

    <!-- Sub-metadata -->
    {txt(68, 356, "107+ OPEN-SOURCE REPOS   ·   GUIDES & WORKSHOPS   ·   PLATFORM & AI POCS", 12.5, fill=MUTED, weight=600, spacing=1.8, family=MONO)}

    <!-- Bottom bar -->
    <rect y="{H - 5}" width="{W}" height="5" fill="url(#accent)"/>
  </g>"""

write_svg(
    "banner.svg",
    W,
    H,
    banner_body,
    "Rodrigo Moreirao. Solving complex problems together with people. 20+ years in Software Development, Cloud Architecture and AI. Based in Amsterdam with 107+ open-source repositories, guides, workshops, and PoCs.",
)


# ==============================================================================
# 2. ACTION BUTTONS (height 40)
# ==============================================================================
buttons = [
    ("btn-guide.svg", "READ ACTIONS GUIDE →", True, CORAL),
    ("btn-labs.svg", "HANDS-ON LABS", False, SKY),
    ("btn-linkedin.svg", "LINKEDIN", False, CORAL),
    ("btn-repos.svg", "ALL 107+ REPOS", False, BORDER_HI),
]
for fname, label, primary, stroke_col in buttons:
    bw = max(112, int(len(label) * 9.8 + 46))
    bh = 40
    if primary:
        fill, stroke, text_col = CORAL, CORAL, BG
    else:
        fill, stroke, text_col = CARD, stroke_col, FG
    body = (
        f'  <rect x="0.75" y="0.75" width="{bw - 1.5}" height="{bh - 1.5}" rx="10" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>\n'
        + "  "
        + txt(bw / 2, 24.5, label, 12.5, fill=text_col, weight=700, spacing=1.4, family=MONO, anchor="middle")
    )
    write_svg(fname, bw, bh, body, label)


# ==============================================================================
# 3. FOUR STAT CARDS (286 x 126 -> displayed at width="24%")
# ==============================================================================
stats = [
    ("stat-years.svg", "20+", "YEARS IN TECH", "Dev, Cloud & AI", CORAL),
    ("stat-repos.svg", "107+", "OPEN-SOURCE REPOS", "Demos, Labs & PoCs", SKY),
    ("stat-langs.svg", "8+", "CORE LANGUAGES", "C#, Python, TS, Go, Rust", AMBER),
    ("stat-base.svg", "AMS", "AMSTERDAM, NL", "Talks & Collaboration", "grad"),
]
for idx, (fname, big, title, sub, acc) in enumerate(stats):
    sw, sh = 286, 126
    num_col = CORAL if acc == "grad" else acc
    inner = "\n".join([
        "  " + txt(24, 58, big, 42, fill=num_col, weight=800, spacing=-1.2),
        "  " + txt(24, 84, title, 12, fill=FG, weight=700, spacing=1.6, family=MONO),
        "  " + txt(24, 106, sub, 13.5, fill=MUTED, weight=400),
    ])
    write_svg(fname, sw, sh, card_frame(sw, sh, acc, f"sc{idx}", inner, glow_r=110), f"{big} {title} — {sub}")


# ==============================================================================
# 4. SECTION DIVIDERS (1200 x 52) — BOTH DARK & LIGHT VARIANTS FOR <picture>
# ==============================================================================
sections = [
    ("section-01", "01", "WHAT I BUILD & SOLVE", "4 CORE DOMAINS", CORAL),
    ("section-02", "02", "FEATURED GUIDES, WORKSHOPS & POCS", "START HERE", SKY),
    ("section-03", "03", "CURRENT FOCUS", "AS OF DEC 2026", AMBER),
    ("section-04", "04", "TOOLBOX", "POLYGLOT BUILDER", CORAL),
    ("section-05", "05", "EXPLORE THE 100+ REPO LAB", "CURATED INDEX", SKY),
]
for base_name, num, title, right_lbl, acc in sections:
    sw, sh = 1200, 52
    title_x = 60
    line_start = title_x + int(len(title) * 11.4) + 22
    line_end = sw - int(len(right_lbl) * 9.0) - 20
    for mode, title_col, sub_col, badge_bg_op in [
        ("dark", FG, SUBTLE, "0.14"),
        ("light", "#0F172A", "#475569", "0.16"),
    ]:
        # Darken accent slightly on light mode for crisp WCAG contrast
        acc_text = acc
        if mode == "light":
            acc_text = {CORAL: "#DC4432", SKY: "#0284C7", AMBER: "#B45309"}.get(acc, acc)
        body = f"""  <rect x="0" y="13" width="44" height="26" rx="7" fill="{acc_text}" fill-opacity="{badge_bg_op}" stroke="{acc_text}" stroke-opacity="0.55" stroke-width="1"/>
  {txt(22, 30.5, num, 12.5, fill=acc_text, weight=700, spacing=1.2, family=MONO, anchor="middle")}
  {txt(title_x, 31.5, title, 16, fill=title_col, weight=800, spacing=1.8)}
  <line x1="{line_start}" y1="26" x2="{line_end}" y2="26" stroke="url(#fade-line)" stroke-width="1.5"/>
  {txt(sw - 2, 30.5, right_lbl, 11.5, fill=sub_col, weight=600, spacing=1.6, family=MONO, anchor="end")}"""
        write_svg(f"{base_name}-{mode}.svg", sw, sh, body, f"Section {num}: {title}")


# ==============================================================================
# 5. FOUR DOMAIN PILLAR CARDS (588 x 216 -> 2x2 grid at width="49%")
# ==============================================================================
pillars = [
    (
        "pillar-agents.svg",
        "AI AGENTS & COPILOT SYSTEMS",
        "Agentic Engineering",
        "Durable workflow harnesses for GitHub Copilot CLI, self-hosted coding agents on AKS, MCP servers on APIM, and Foundry model lifecycle tooling.",
        "GHCopilotWorkflowDAG  ·  SelfHostedGHCopilotAgent  ·  Foundry LCM",
        CORAL,
    ),
    (
        "pillar-cloud.svg",
        "CLOUD-NATIVE & AKS PLATFORMS",
        "Platform Engineering",
        "Internal developer sandboxes on AKS in Go, multi-region Azure architectures, Terraform-to-AVM migration, Dev Box automation, and chaos drills.",
        "AKSAgentSandbox  ·  AKSMultiRegion  ·  tf2avm  ·  DevBox",
        SKY,
    ),
    (
        "pillar-security.svg",
        "DEVSECOPS & GITHUB AT SCALE",
        "Supply-Chain & Identity",
        "Opinionated blueprints for securing third-party GitHub Actions, multi-tenant Entra ID patterns, APIM governance, and GHE Sentinel automation.",
        "securing-third-party-github-actions  ·  GHESentinel  ·  Entra ID",
        AMBER,
    ),
    (
        "pillar-labs.svg",
        "WORKSHOPS, DEMOS & RAPID POCS",
        "Learning by Building",
        "Hands-on modernization labs, conference slide decks, hackathon prototypes, and weekend builds spanning Rust desktop apps to interactive games.",
        "modernize-gh-copilot-labs  ·  taskpilot  ·  FinanceViz  ·  107+ repos",
        "grad",
    ),
]
for idx, (fname, kicker, title, desc, footer, acc) in enumerate(pillars):
    pw, ph = 588, 216
    kicker_col = CORAL if acc == "grad" else acc
    inner = "\n".join([
        "  " + txt(28, 38, kicker, 11.5, fill=kicker_col, weight=700, spacing=1.8, family=MONO),
        "  " + txt(28, 72, title, 25, fill=FG, weight=800, spacing=-0.4),
        wrap_para(28, 102, desc, 15, 58, fill=MUTED, lh=1.5),
        f'  <line x1="28" y1="{ph - 44}" x2="{pw - 28}" y2="{ph - 44}" stroke="{BORDER}" stroke-width="1"/>',
        "  " + txt(28, ph - 19, footer, 12, fill=SUBTLE, weight=600, family=MONO),
        "  " + txt(pw - 28, ph - 19, "→", 15, fill=kicker_col, weight=700, anchor="end"),
    ])
    write_svg(fname, pw, ph, card_frame(pw, ph, acc, f"pl{idx}", inner), f"{title}: {desc}")


# ==============================================================================
# 6. SIX FEATURED SHOWCASE CARDS (388 x 244 -> 2 rows of 3 at width="32.3%")
# ==============================================================================
featured = [
    (
        "feat-actions.svg",
        "GUIDE + 30-MIN SLIDES",
        "Securing 3rd-Party Actions",
        "Opinionated guide & timed slide deck on onboarding, adopting, and monitoring GitHub Actions at scale.",
        "CC-BY-4.0  ·  GitHub Pages",
        CORAL,
    ),
    (
        "feat-modernize.svg",
        "3-LAB WORKSHOP",
        "Copilot Modernization Labs",
        "Three labs comparing Copilot Upgrade, Modernization CLI, and a custom agent porting .NET 4.8 to FastAPI.",
        "PowerShell  ·  .NET  ·  FastAPI",
        SKY,
    ),
    (
        "feat-dag.svg",
        "AGENT HARNESS",
        "StoryForge Workflow DAG",
        "Durable TypeScript harness for Copilot CLI orchestrating subagent DAGs with retries, resume, and SSE.",
        "TypeScript  ·  Copilot CLI",
        AMBER,
    ),
    (
        "feat-sandbox.svg",
        "PLATFORM POC",
        "DevSandbox on AKS",
        "Internal developer platform in Go for isolated, persistent AKS sandboxes with OpenAPI and security specs.",
        "Go  ·  AKS  ·  OpenAPI",
        SKY,
    ),
    (
        "feat-selfhosted.svg",
        "INFRASTRUCTURE POC",
        "Self-Hosted Copilot Agent",
        "Run GitHub Copilot coding agent jobs on ephemeral ARC runners in AKS behind Azure Firewall controls.",
        "AKS  ·  ARC  ·  PowerShell",
        CORAL,
    ),
    (
        "feat-foundry.svg",
        "PLATFORM TOOLING",
        "Foundry Models LCM",
        "Track lifecycle stages and retirement dates of deployed Microsoft Foundry & Azure OpenAI models across regions.",
        "PowerShell  ·  Foundry  ·  CSV",
        EMERALD,
    ),
]
for idx, (fname, badge_txt, title, desc, meta, acc) in enumerate(featured):
    fw, fh = 388, 244
    badge_svg, _ = pill(24, 24, badge_txt, acc, size=10.5, pad_x=11, h=23)
    inner = "\n".join([
        "  " + badge_svg.replace("\n", "\n  "),
        "  " + txt(24, 82, title, 21.5, fill=FG, weight=800, spacing=-0.4),
        wrap_para(24, 112, desc, 14.5, 38, fill=MUTED, lh=1.5),
        f'  <line x1="24" y1="{fh - 46}" x2="{fw - 24}" y2="{fh - 46}" stroke="{BORDER}" stroke-width="1"/>',
        "  " + txt(24, fh - 20, meta, 11.5, fill=SUBTLE, weight=600, family=MONO),
        "  " + txt(fw - 24, fh - 20, "OPEN →", 11.5, fill=acc, weight=700, spacing=1.0, family=MONO, anchor="end"),
    ])
    write_svg(fname, fw, fh, card_frame(fw, fh, acc, f"ft{idx}", inner, glow_r=120), f"{title} ({badge_txt}): {desc}")


# ==============================================================================
# 7. FOUR CURRENT FOCUS CARDS (588 x 146 -> 2x2 grid at width="49%")
# ==============================================================================
focus_items = [
    (
        "focus-1.svg",
        "01",
        "Agentic Modernization & Custom Skills",
        "Turning legacy migrations into repeatable, test-verified workflows with Copilot CLI and custom skills.",
        CORAL,
    ),
    (
        "focus-2.svg",
        "02",
        "Sandboxed AI Platforms on Kubernetes",
        "Running isolated developer and AI coding agent workloads safely on AKS with crisp network and identity boundaries.",
        SKY,
    ),
    (
        "focus-3.svg",
        "03",
        "GitHub Supply-Chain Security at Scale",
        "Practical governance, SHA pinning, and monitoring playbooks so enterprise platform teams ship safely without slowing down.",
        AMBER,
    ),
    (
        "focus-4.svg",
        "04",
        "Collaborative Workshops & Live Demos",
        "Co-building runnable labs where developers and architects solve real problems together instead of watching slides alone.",
        EMERALD,
    ),
]
for idx, (fname, num, title, desc, acc) in enumerate(focus_items):
    fw, fh = 588, 146
    inner = "\n".join([
        f'  <rect x="24" y="26" width="36" height="24" rx="6" fill="{acc}" fill-opacity="0.14" stroke="{acc}" stroke-opacity="0.5"/>',
        "  " + txt(42, 42, num, 11.5, fill=acc, weight=700, family=MONO, anchor="middle"),
        "  " + txt(72, 44, title, 18.5, fill=FG, weight=700, spacing=-0.2),
        wrap_para(24, 76, desc, 14.5, 62, fill=MUTED, lh=1.48),
    ])
    write_svg(fname, fw, fh, card_frame(fw, fh, acc, f"fc{idx}", inner, glow_r=100), f"{title}: {desc}")


# ==============================================================================
# 8. TOOLBOX MATRIX (1200 x 236)
# ==============================================================================
TW, TH = 1200, 236
toolbox_cols = [
    ("LANGUAGES", CORAL, ["C# / .NET", "Python", "TypeScript", "PowerShell", "Go", "Rust", "Bicep", "Shell"]),
    ("CLOUD & PLATFORM", SKY, ["Azure", "AKS / K8s", "Docker", "APIM", "Entra ID", "Azure Firewall", "Dev Box", "Terraform / AVM"]),
    ("AI & AGENTIC DEV", AMBER, ["GitHub Copilot", "Copilot CLI", "Microsoft Foundry", "MCP", "LiteLLM", "Custom Agents", "Agent Skills", "Workflow DAGs"]),
    ("DEVSECOPS & DELIVERY", EMERALD, ["GitHub Actions", "GH Enterprise", "ARC Runners", "Supply-Chain Sec", "Codespaces", "Azure DevOps", "Chaos Eng", "OpenAPI"]),
]
tb_elems = [
    f'  <rect x="0.75" y="0.75" width="{TW - 1.5}" height="{TH - 1.5}" rx="16" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>',
    f'  <rect x="0.75" y="0.75" width="{TW - 1.5}" height="4" rx="2" fill="url(#accent)"/>',
]
col_w = 272
col_gap = 20
start_x = 26
for c_idx, (heading, acc, tags) in enumerate(toolbox_cols):
    cx = start_x + c_idx * (col_w + col_gap)
    if c_idx > 0:
        div_x = cx - col_gap / 2
        tb_elems.append(f'  <line x1="{div_x}" y1="28" x2="{div_x}" y2="{TH - 26}" stroke="{BORDER}" stroke-width="1"/>')
    tb_elems.append(f'  <circle cx="{cx + 5}" cy="40" r="4" fill="{acc}"/>')
    tb_elems.append("  " + txt(cx + 16, 44, heading, 12, fill=acc, weight=700, spacing=1.6, family=MONO))

    # Flow tags neatly inside column width
    cur_x = cx
    cur_y = 66
    row_h = 38
    for tag in tags:
        # Estimate pill width cleanly
        tw_tag = int(len(tag) * 7.8 + 24)
        if cur_x + tw_tag > cx + col_w and cur_x > cx:
            cur_x = cx
            cur_y += row_h
        tb_elems.append(
            f'  <rect x="{cur_x}" y="{cur_y}" width="{tw_tag}" height="28" rx="8" '
            f'fill="{CARD_INNER}" stroke="{BORDER_HI}" stroke-width="1"/>'
        )
        tb_elems.append(
            "  " + txt(cur_x + tw_tag / 2, cur_y + 18.5, tag, 12.5, fill=FG, weight=500, anchor="middle")
        )
        cur_x += tw_tag + 8

write_svg(
    "toolbox.svg",
    TW,
    TH,
    "\n".join(tb_elems),
    "Toolbox: Languages (C#/.NET, Python, TypeScript, PowerShell, Go, Rust, Bicep, Shell), Cloud and Platform (Azure, AKS/Kubernetes, Docker, APIM, Entra ID, Azure Firewall, Dev Box, Terraform/AVM), AI and Agentic Dev (GitHub Copilot, Copilot CLI, Microsoft Foundry, MCP, LiteLLM, Custom Agents, Agent Skills, Workflow DAGs), DevSecOps and Delivery (GitHub Actions, GitHub Enterprise, ARC Runners, Supply-Chain Security, Codespaces, Azure DevOps, Chaos Engineering, OpenAPI).",
)


# ==============================================================================
# 9. BOTTOM CTA BANNER (1200 x 176)
# ==============================================================================
CW, CH = 1200, 176
cta_body = f"""  <defs>
    <radialGradient id="cta-glow-l" cx="0.12" cy="0.5" r="0.45">
      <stop offset="0" stop-color="{CORAL}" stop-opacity="0.20"/>
      <stop offset="1" stop-color="{CORAL}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cta-glow-r" cx="0.88" cy="0.5" r="0.45">
      <stop offset="0" stop-color="{SKY}" stop-opacity="0.20"/>
      <stop offset="1" stop-color="{SKY}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cta-clip"><rect width="{CW}" height="{CH}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#cta-clip)">
    <rect width="{CW}" height="{CH}" fill="{CARD}"/>
    <rect width="{CW}" height="{CH}" fill="url(#cta-glow-l)"/>
    <rect width="{CW}" height="{CH}" fill="url(#cta-glow-r)"/>
    <rect x="0.75" y="0.75" width="{CW - 1.5}" height="{CH - 1.5}" rx="18" fill="none" stroke="url(#coral-sky)" stroke-opacity="0.65" stroke-width="1.5"/>
    {txt(56, 48, "LET'S BUILD SOMETHING TOGETHER", 11.5, fill=CORAL, weight=700, spacing=2.0, family=MONO)}
    {txt(56, 88, "Have a complex cloud, AI, or platform problem to unpack?", 28, fill=FG, weight=800, spacing=-0.5)}
    {txt(56, 126, "Open to conference talks, hands-on workshops, architecture chats, and building PoCs together.", 15.5, fill=MUTED, weight=400)}

    <!-- Right-side CTA button visual -->
    <rect x="912" y="62" width="236" height="52" rx="12" fill="{CORAL}"/>
    {txt(1030, 93, "CONNECT ON LINKEDIN →", 13.5, fill=BG, weight=800, spacing=1.2, family=MONO, anchor="middle")}
  </g>"""

write_svg(
    "cta.svg",
    CW,
    CH,
    cta_body,
    "Have a complex cloud, AI, or platform problem to unpack? Always open to conference talks, hands-on workshops, architecture chats, and building PoCs together. Connect on LinkedIn.",
)

print(f"Generated {len(list(OUT.glob('*.svg')))} SVG assets in {OUT}")
