import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import matplotlib.patheffects as pe

# ── Color palette ──────────────────────────────────────────────────────────
C_BG      = "#0F1117"   # slide background
C_PANEL   = "#1A1D27"   # card background
C_BORDER  = "#2A2D3A"   # card border
C_BLUE    = "#4A9EFF"   # our engine
C_RED     = "#FF5C5C"   # deep blue
C_GREEN   = "#4AE68A"   # win
C_YELLOW  = "#FFD166"   # draw
C_GRAY    = "#A0A8C0"   # neutral text
C_WHITE   = "#F0F2FF"   # primary text
C_STOCK   = "#9B8AFF"   # stockfish
C_DARK_BLUE  = "#1A2E4A"
C_DARK_RED   = "#3A1A1A"
C_DARK_STOCK = "#1E1A3A"

fig, ax = plt.subplots(figsize=(16, 9))
fig.patch.set_facecolor(C_BG)
ax.set_facecolor(C_BG)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis("off")

# ── Helper: rounded rect ───────────────────────────────────────────────────
def box(ax, x, y, w, h, fc, ec, radius=0.35, alpha=1.0, zorder=2):
    p = FancyBboxPatch(
        (x - w/2, y - h/2), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=1.6,
        alpha=alpha, zorder=zorder
    )
    ax.add_patch(p)

def label(ax, x, y, txt, size=12, color=C_WHITE, weight="normal",
          ha="center", va="center", zorder=5):
    ax.text(x, y, txt, fontsize=size, color=color, fontweight=weight,
            ha=ha, va=va, zorder=zorder,
            fontfamily="DejaVu Sans")

def arrow(ax, x1, y1, x2, y2, color=C_GRAY, lw=1.8, style="->"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color,
                                lw=lw, connectionstyle="arc3,rad=0"))

# ══════════════════════════════════════════════════════════════════════════
# Title strip
# ══════════════════════════════════════════════════════════════════════════
label(ax, 8, 8.45, "How We Evaluate: Position Comparison Framework",
      size=17, weight="bold", color=C_WHITE)

# ══════════════════════════════════════════════════════════════════════════
# ROW 1 — source position (top center)
# ══════════════════════════════════════════════════════════════════════════
bw, bh = 3.6, 0.88
bx, by = 8.0, 7.35
box(ax, bx, by, bw, bh, "#1E2235", "#5C6080", radius=0.28)

# chess board mini icon (4×4 squares)
sq = 0.085
for r in range(4):
    for c in range(4):
        fc = "#D9C99A" if (r + c) % 2 == 0 else "#7A6040"
        rect = plt.Rectangle((bx - 0.22 + c*sq*2, by - sq*2 + r*sq*2),
                              sq*2, sq*2, facecolor=fc, zorder=4)
        ax.add_patch(rect)

label(ax, bx + 0.35, by + 0.18, "Game Position", size=13,
      weight="bold", color=C_WHITE)
label(ax, bx + 0.35, by - 0.18, "from 1997 Kasparov vs Deep Blue games",
      size=9, color=C_GRAY)

# ══════════════════════════════════════════════════════════════════════════
# ROW 2 — split arrows + move boxes
# ══════════════════════════════════════════════════════════════════════════
# diagonal arrows from source
arrow(ax, 6.6, 6.92, 4.7, 6.05, color=C_BLUE, lw=2.2)
arrow(ax, 9.4, 6.92, 11.3, 6.05, color=C_RED, lw=2.2)

# Left box — Our Engine
lx, ly = 4.0, 5.55
box(ax, lx, ly, 3.4, 0.88, C_DARK_BLUE, C_BLUE, radius=0.28)
label(ax, lx, ly + 0.22, "Our Engine's Move", size=12, weight="bold", color=C_BLUE)
label(ax, lx, ly - 0.20, "Deeper-Blue chooses best move", size=9, color=C_GRAY)

# Right box — Deep Blue
rx, ry = 12.0, 5.55
box(ax, rx, ry, 3.4, 0.88, C_DARK_RED, C_RED, radius=0.28)
label(ax, rx, ry + 0.22, "Deep Blue's Actual Move", size=12, weight="bold", color=C_RED)
label(ax, rx, ry - 0.20, "Move played in the 1997 game", size=9, color=C_GRAY)

# ══════════════════════════════════════════════════════════════════════════
# ROW 3 — Stockfish judges
# ══════════════════════════════════════════════════════════════════════════
arrow(ax, lx, 5.10, lx, 4.30, color=C_BLUE, lw=2.2)
arrow(ax, rx, 5.10, rx, 4.30, color=C_RED, lw=2.2)

sx, sy = 4.0, 3.80
box(ax, sx, sy, 3.4, 0.88, C_DARK_STOCK, C_STOCK, radius=0.28)
label(ax, sx, sy + 0.22, "Stockfish Evaluation", size=12, weight="bold", color=C_STOCK)
label(ax, sx, sy - 0.20, "Score  A  (centipawns)", size=10, color=C_GRAY)

dx, dy = 12.0, 3.80
box(ax, dx, dy, 3.4, 0.88, C_DARK_STOCK, C_STOCK, radius=0.28)
label(ax, dx, dy + 0.22, "Stockfish Evaluation", size=12, weight="bold", color=C_STOCK)
label(ax, dx, dy - 0.20, "Score  B  (centipawns)", size=10, color=C_GRAY)

# ══════════════════════════════════════════════════════════════════════════
# ROW 4 — delta computation
# ══════════════════════════════════════════════════════════════════════════
arrow(ax, sx, 3.35, 7.4, 2.58, color=C_BLUE, lw=2.2)
arrow(ax, dx, 3.35, 8.6, 2.58, color=C_RED, lw=2.2)

cx, cy = 8.0, 2.20
box(ax, cx, cy, 3.8, 0.72, "#1C1C2E", "#7070C0", radius=0.28)
label(ax, cx, cy + 0.15, "delta = Score A  −  Score B", size=13, weight="bold", color=C_WHITE)
label(ax, cx, cy - 0.20, "A = our position  |  B = Deep Blue's position",
      size=9, color=C_GRAY)

# ══════════════════════════════════════════════════════════════════════════
# ROW 5 — three outcome boxes
# ══════════════════════════════════════════════════════════════════════════
arrow(ax, cx - 1.5, 1.84, 3.6, 1.20, color=C_GREEN, lw=2.0)
arrow(ax, cx,       1.84, cx, 1.20,   color=C_YELLOW, lw=2.0)
arrow(ax, cx + 1.5, 1.84, 12.4, 1.20, color=C_RED, lw=2.0)

# Win box
wx, wy = 3.4, 0.78
box(ax, wx, wy, 3.6, 0.80, "#0E2A1A", C_GREEN, radius=0.28)
label(ax, wx, wy + 0.18, "Our Move Wins", size=12, weight="bold", color=C_GREEN)
label(ax, wx, wy - 0.18, "delta > +10 cp", size=10, color="#80E8AA")

# Draw box
dbox_x, dbox_y = 8.0, 0.78
box(ax, dbox_x, dbox_y, 3.6, 0.80, "#2A2510", C_YELLOW, radius=0.28)
label(ax, dbox_x, dbox_y + 0.18, "Draw", size=12, weight="bold", color=C_YELLOW)
label(ax, dbox_x, dbox_y - 0.18, "−10 cp ≤ delta ≤ +10 cp", size=10, color="#FFE080")

# Loss box
lbox_x, lbox_y = 12.6, 0.78
box(ax, lbox_x, lbox_y, 3.6, 0.80, "#2A0E0E", C_RED, radius=0.28)
label(ax, lbox_x, lbox_y + 0.18, "Deep Blue Wins", size=12, weight="bold", color=C_RED)
label(ax, lbox_x, lbox_y - 0.18, "delta < −10 cp", size=10, color="#FF9090")

# ══════════════════════════════════════════════════════════════════════════
# Legend strip (bottom right)
# ══════════════════════════════════════════════════════════════════════════
legend_x, legend_y = 13.9, 5.9
box(ax, legend_x, legend_y, 3.6, 1.80, "#14161E", "#3A3D50", radius=0.22)
label(ax, legend_x, legend_y + 0.60, "Legend", size=10, weight="bold", color=C_GRAY)

dot_props = dict(ha="left", va="center", zorder=6)
for i, (col, txt) in enumerate([
    (C_BLUE,  "Deeper-Blue (our engine)"),
    (C_RED,   "Deep Blue (1997 IBM)"),
    (C_STOCK, "Stockfish (judge)"),
]):
    cy_l = legend_y + 0.18 - i * 0.44
    circ = plt.Circle((legend_x - 1.45, cy_l), 0.06, color=col, zorder=6)
    ax.add_patch(circ)
    ax.text(legend_x - 1.30, cy_l, txt, fontsize=9, color=C_GRAY, **dot_props)

# ══════════════════════════════════════════════════════════════════════════
# Footnote
# ══════════════════════════════════════════════════════════════════════════
label(ax, 8.0, 0.10,
      "cp = centipawn   |   1 pawn = 100 cp   |   Threshold ±10 cp separates wins from draws",
      size=8.5, color="#606880")

plt.tight_layout(pad=0)
plt.savefig("/home/user/Deeper-Blue/slide_1_2_diagram.png",
            dpi=180, bbox_inches="tight", facecolor=C_BG)
print("Saved.")
