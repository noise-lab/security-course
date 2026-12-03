#!/usr/bin/env python3
"""Draw the two figures for the Autumn 2026 final (student + solution versions).

optout.png      a mock "Your Privacy Choices" page with four numbered features,
                each a dark pattern the student classifies
pipeline.png    the four stages of the AI-training copyright picture, lettered
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle

FONT = "Helvetica Neue"
SCALE = 0.55


def box(ax, x, y, w, h, text, fc="#ffffff", ec="#333333", fs=9, lw=1.2, style="round,pad=0.02", color="#000000", weight="normal"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=style, fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, family=FONT, color=color, weight=weight)


def tag(ax, x, y, n, solution_text=None):
    ax.add_patch(Circle((x, y), 0.22, fc="#1d4ed8", ec="#1d4ed8"))
    ax.text(x, y, str(n), ha="center", va="center", fontsize=9, family=FONT, color="white", weight="bold")
    if solution_text:
        ax.text(x + 0.32, y, solution_text, ha="left", va="center", fontsize=8, family=FONT, color="#b91c1c", weight="bold")


def setup(w, h):
    fig, ax = plt.subplots(figsize=(w * SCALE, h * SCALE))
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(f"{name}.png", dpi=300, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


# ------------------------------------------------------------- opt-out page
def optout(solution):
    fig, ax = setup(9.6, 7.4)
    # browser chrome
    ax.add_patch(Rectangle((0.2, 0.2), 9.2, 7.0, fc="#ffffff", ec="#555555", lw=1.4))
    ax.add_patch(Rectangle((0.2, 6.6), 9.2, 0.6, fc="#e5e7eb", ec="#555555", lw=1.4))
    ax.text(0.5, 6.9, "shopmart.example/privacy-choices", ha="left", va="center", fontsize=8.5, family=FONT, color="#374151")
    ax.text(4.8, 6.1, "Your Privacy Choices", ha="center", va="center", fontsize=12, family=FONT, weight="bold")

    # 1: separate forms for sale and sharing
    ax.text(0.6, 5.5, "Which request would you like to make?  (one request per form)", ha="left", va="center", fontsize=8.5, family=FONT)
    ax.add_patch(Circle((0.85, 5.05), 0.1, fc="white", ec="#333333"))
    ax.text(1.1, 5.05, "Do not SELL my personal information", ha="left", va="center", fontsize=8.5, family=FONT)
    ax.add_patch(Circle((0.85, 4.65), 0.1, fc="white", ec="#333333"))
    ax.text(1.1, 4.65, "Do not SHARE my personal information", ha="left", va="center", fontsize=8.5, family=FONT)
    ax.text(1.1, 4.3, "(to make both requests, submit this form twice)", ha="left", va="center", fontsize=7.5, family=FONT, color="#6b7280")
    tag(ax, 7.9, 4.85, 1, "obstruction" if solution else None)

    # 2: ambiguous toggle
    ax.text(0.6, 3.7, "Sale of personal data.  You may exercise your right to opt out.", ha="left", va="center", fontsize=8.5, family=FONT)
    ax.add_patch(FancyBboxPatch((0.7, 3.0), 1.1, 0.42, boxstyle="round,pad=0.02,rounding_size=0.2", fc="#9ca3af", ec="#6b7280"))
    ax.add_patch(Circle((1.59, 3.21), 0.17, fc="white", ec="#6b7280"))
    ax.text(0.95, 3.21, "Yes", ha="center", va="center", fontsize=8, family=FONT, color="white", weight="bold")
    tag(ax, 7.9, 3.25, 2, "misdirection" if solution else None)

    # 3: ID upload
    ax.text(0.6, 2.4, "To process your request, upload a photo of your government ID", ha="left", va="center", fontsize=8.5, family=FONT)
    box(ax, 0.7, 1.7, 2.2, 0.45, "Choose file...", fc="#f3f4f6", ec="#9ca3af", fs=8)
    ax.text(3.05, 1.92, "and your home address:", ha="left", va="center", fontsize=8.5, family=FONT)
    ax.add_patch(Rectangle((5.55, 1.7), 1.95, 0.45, fc="#ffffff", ec="#9ca3af", lw=1.0))
    tag(ax, 7.9, 1.92, 3, "obstruction" if solution else None)

    # 4: button asymmetry
    box(ax, 0.7, 0.55, 4.0, 0.75, "Keep personalization on", fc="#16a34a", ec="#15803d", fs=9.5, color="white", weight="bold")
    ax.text(4.95, 0.92, "submit opt-out request", ha="left", va="center", fontsize=7, family=FONT, color="#6b7280")
    tag(ax, 7.9, 0.92, 4, "interface interference" if solution else None)
    save(fig, "optout-solution" if solution else "optout")


# --------------------------------------------------------- training pipeline
def pipeline(solution):
    # vertical flow: four stages top to bottom; the solution version adds notes at the right
    w = 8.6 if solution else 4.6
    fig, ax = setup(w, 7.6)
    stages = [
        ("A", "Download 7 million\nbooks from a\npirate library", "#fee2e2", "not fair use\n(the court penalized this)"),
        ("B", "Buy print copies,\ncut the bindings,\nscan them", "#fef9c3", "fair use (format shift)"),
        ("C", "Train the\nlanguage model\non the text", "#dbeafe", "fair use; training\n\"exceedingly transformative\""),
        ("D", "On request, the model\nsummarizes a book\nor writes in its style", "#dcfce7", "factor 4, market effect\n(substitution; dilution\nargued, not yet shown)"),
    ]
    ax.text(2.3, 7.3, "An AI company builds a model\nfrom books (as drawn in class)", ha="center", va="center", fontsize=8.5, family=FONT, weight="bold")
    y = 5.5
    for letter, text, fc, note in stages:
        box(ax, 0.9, y, 3.2, 1.25, text, fc=fc if solution else "#f3f4f6", fs=7)  # student version: no colour hint
        ax.add_patch(Circle((0.9, y + 1.25), 0.22, fc="#1d4ed8", ec="#1d4ed8"))
        ax.text(0.9, y + 1.25, letter, ha="center", va="center", fontsize=9, family=FONT, color="white", weight="bold")
        if letter != "D":
            ax.add_patch(FancyArrowPatch((2.5, y), (2.5, y - 0.45), arrowstyle="-|>", mutation_scale=11, color="#333333", lw=1.4))
        if solution:
            ax.text(4.4, y + 0.62, note, ha="left", va="center", fontsize=7.5, family=FONT, color="#b91c1c", weight="bold")
        y -= 1.75
    save(fig, "pipeline-solution" if solution else "pipeline")


for s in (False, True):
    optout(s); pipeline(s)
print("done")
