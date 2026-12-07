"""Shared V2.0 plotting style; call apply_style before creating figures."""
import matplotlib as mpl

COLORS = {
    "navy": "#173B67", "baseline": "#245DA8", "modified": "#C33D3D",
    "optimized": "#258579", "comparison": "#8055A5", "reference": "#808080",
    "light_blue": "#DCEAF7", "gain_layer": "#F4DF83",
}
LAYERS = {
    "n_plus": "#4879B5", "p_gain": "#F4DF83", "bulk": "#DCEAF7",
    "back_contact": "#CDA1AC", "jte_gte": "#A99BCB", "p_stop": "#343B73",
    "metal": "#A4AAB2", "oxide": "#DCE6DC",
}

def apply_style(presentation=False):
    """Compact defaults; use presentation=True for a large projected plot."""
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Noto Sans CJK SC", "Microsoft YaHei", "DejaVu Sans"],
        "mathtext.fontset": "stix",
        "font.size": 16 if presentation else 11,
        "axes.labelsize": 20 if presentation else 12,
        "axes.titlesize": 18 if presentation else 13,
        "xtick.labelsize": 16 if presentation else 10,
        "ytick.labelsize": 16 if presentation else 10,
        "legend.fontsize": 16 if presentation else 10,
        "lines.linewidth": 3 if presentation else 1.8,
        "lines.markersize": 7 if presentation else 4,
        "axes.linewidth": 1,
        "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "figure.dpi": 150,
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True,
        "xtick.major.size": 4.5, "ytick.major.size": 4.5,
        "xtick.minor.size": 2.5, "ytick.minor.size": 2.5,
        "axes.grid": False, "grid.color": "#D0D5DC",
        "grid.linewidth": .5, "grid.alpha": .5,
        "legend.frameon": False, "legend.handlelength": 2.5,
        "savefig.dpi": 600, "pdf.fonttype": 42, "svg.fonttype": "none",
        "axes.prop_cycle": mpl.cycler(color=[COLORS[k] for k in
            ("baseline", "modified", "optimized", "comparison", "reference")]),
    })
