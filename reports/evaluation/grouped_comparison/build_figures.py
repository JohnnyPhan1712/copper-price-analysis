"""Vẽ hình cho báo cáo so sánh tách nhóm từ tables/. Ghi ra figures/."""
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

from load_predictions import CONTEXTS, FS_LIST, OUT

FIG = Path(__file__).resolve().parent / "figures"
BLUE, ORANGE, RED = "#2a78d6", "#eb6834", "#e34948"
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#898781", "#e1e0d9"
SURFACE = "#ffffff"
# xanh = TPE (hoặc mô hình) tốt hơn, đỏ = tệ hơn, xám = ngang nhau
DIVERGING = LinearSegmentedColormap.from_list("blue_gray_red", [BLUE, "#f0efec", RED])
OBJ = {"residual": "Residual", "direct": "Direct"}
CTX_LABEL = ["80/20\nExpanding", "90/10\nExpanding", "90/10\nRolling", "90/10\nRecency", "92,5/7,5\nExpanding",
             "95/5\nExpanding"]

plt.rcParams.update({
    "font.family": "Segoe UI", "font.size": 9, "text.color": INK, "axes.labelcolor": INK2, "axes.edgecolor": "#c3c2b7",
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left", "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE, "grid.color": GRID, "grid.linewidth": 0.7, "axes.axisbelow": True,
})


def read(name: str) -> pd.DataFrame:
    return pd.read_csv(OUT / f"{name}.csv")


def vi(x: float, digits: int = 1, sign: bool = False) -> str:
    return f"{x:{'+' if sign else ''}.{digits}f}".replace(".", ",").replace("-", "−")


def finish(fig: plt.Figure, name: str) -> None:
    fig.savefig(FIG / f"{name}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def heat(ax: plt.Axes, data: np.ndarray, limit: float, rows: list[str], cols: list[str], digits: int = 1) -> None:
    ax.imshow(data, cmap=DIVERGING, vmin=-limit, vmax=limit, aspect="auto")
    for (i, j), v in np.ndenumerate(data):
        if not np.isnan(v):
            ax.text(j, i, vi(v, digits, True) + "%", ha="center", va="center", fontsize=8,
                    color="#ffffff" if abs(v) > 0.72 * limit else INK)
    ax.set_xticks(range(len(cols)), cols, fontsize=8)
    ax.set_yticks(range(len(rows)), rows)
    ax.set_xticks(np.arange(-0.5, len(cols)), minor=True)
    ax.set_yticks(np.arange(-0.5, len(rows)), minor=True)
    ax.grid(which="minor", color=SURFACE, linewidth=2)
    ax.tick_params(which="both", length=0)
    ax.spines[:].set_visible(False)


def fig_direct_residual() -> None:
    d = read("g1_residual_vs_direct_summary").iloc[::-1].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(7, 3.4))
    for i, r in d.iterrows():
        ax.plot([r["MAE_residual"], r["MAE_direct"]], [i, i], color="#c3c2b7", lw=2, zorder=1)
        ax.text(r["MAE_direct"] * 1.08, i, vi(r["MAE_direct"], 3), va="center", fontsize=8, color=INK2)
        ax.text(r["MAE_residual"] / 1.08, i, vi(r["MAE_residual"], 3), va="center", ha="right", fontsize=8, color=INK2)
    ax.scatter(d["MAE_direct"], d.index, s=60, color=ORANGE, label="Direct", zorder=2)
    ax.scatter(d["MAE_residual"], d.index, s=60, color=BLUE, label="Residual", zorder=2)
    ax.set_xscale("log")
    ax.set_xlim(0.055, 2.2)
    ax.set_xticks([0.1, 0.2, 0.5, 1], ["0,1", "0,2", "0,5", "1,0"])
    ax.minorticks_off()
    ax.set_yticks(d.index, d["label"])
    ax.grid(axis="x")
    ax.set_xlabel("MAE (USD/lb, thang log; càng sang trái càng tốt)")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=2)
    finish(fig, "fig1_direct_vs_residual")


def fig_sa_tpe_heat() -> None:
    d = read("g2_sa_vs_tpe_cells")
    fig, axes = plt.subplots(2, 1, figsize=(7, 5.6))
    for ax, obj, limit in zip(axes, ("residual", "direct"), (30, 60)):
        p = d[d["objective"] == obj].set_index(["fs", "ratio", "scheme"])["MAE_change_pct"]
        data = np.array([[p[(fs, r, s)] for r, s in CONTEXTS] for fs in FS_LIST])
        heat(ax, data, limit, FS_LIST, CTX_LABEL)
        ax.set_title(f"{OBJ[obj]}: TPE có MAE thấp hơn SA ở {int((data < 0).sum())}/36 ô")
    fig.tight_layout(h_pad=1.5)
    finish(fig, "fig2_sa_vs_tpe_heatmap")


def fig_sa_tpe_runs() -> None:
    m = read("metrics_by_seed_all_methods")
    m = m[m["method"].isin(["SA-LSTM", "TPE-LSTM"])]
    p = m.pivot_table(index=["objective", "fs", "ratio", "scheme", "seed"], columns="method", values="MAE").reset_index()
    p["chg"] = (p["TPE-LSTM"] / p["SA-LSTM"] - 1) * 100
    rng = np.random.default_rng(0)
    fig, axes = plt.subplots(1, 2, figsize=(7, 3.2))
    for ax, obj in zip(axes, ("residual", "direct")):
        top = p.loc[p["objective"] == obj, "chg"].max()
        lim = (p.loc[p["objective"] == obj, "chg"].min() - 10, top * 1.15)
        for i, fs in enumerate(FS_LIST):
            v = p[(p["objective"] == obj) & (p["fs"] == fs)]["chg"].to_numpy()
            x = i + rng.uniform(-0.22, 0.22, len(v))
            ax.scatter(x, v, s=18, color=np.where(v < 0, BLUE, RED), alpha=0.65, linewidths=0)
            ax.plot([i - 0.32, i + 0.32], [np.median(v)] * 2, color=INK, lw=2)
            ax.text(i, lim[1] * 0.99, f"{(v < 0).sum()}/30", ha="center", va="top", fontsize=8, color=INK2)
        ax.axhline(0, color=MUTED, lw=1)
        ax.set_ylim(*lim)
        ax.set_xticks(range(6), FS_LIST, fontsize=8)
        ax.grid(axis="y")
        ax.set_title(OBJ[obj])
    axes[0].set_ylabel("MAE của TPE so với SA (%)")
    fig.tight_layout()
    finish(fig, "fig3_sa_vs_tpe_runs")


def fig_search() -> None:
    d = read("g2_search_points")
    fig, axes = plt.subplots(1, 2, figsize=(7, 3.2))
    for ax, obj in zip(axes, ("direct", "residual")):
        g = d[d["objective"] == obj]
        ax.axhline(0, color=MUTED, lw=1)
        ax.axvline(0, color=MUTED, lw=1)
        ax.scatter(g["val"] * 100, g["test"] * 100, s=34, color=BLUE, edgecolor=SURFACE, linewidth=1)
        both = ((g["val"] < 0) & (g["test"] < 0)).sum()
        ax.set_title(f"{OBJ[obj]}: tốt hơn ở cả hai {both}/30")
        ax.set_xlabel("Validation MSE, TPE so với SA (%)")
        ax.grid(True)
    axes[0].set_ylabel("Test MAE 80/20, TPE so với SA (%)")
    fig.tight_layout()
    finish(fig, "fig4_search_validation_vs_test")


def fig_methods() -> None:
    d = read("g3_methods_residual_cells")
    mean = d.groupby(["method", "ratio"])["MAE"].mean().unstack()
    rel = (mean / mean.loc["Naive"] - 1) * 100
    order = rel.drop(index="Naive")[0.9].sort_values(ascending=False).index
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 3.2), sharey=True)
    for ax, (ratio, name) in zip(axes, ((0.8, "80/20"), (0.9, "90/10"), (0.925, "92,5/7,5"), (0.95, "95/5"))):
        for i, method in enumerate(order):
            v = rel.loc[method, ratio]
            if np.isnan(v):
                ax.text(0.4, i, "không chạy", va="center", fontsize=7, color=MUTED)
                continue
            ax.plot([0, v], [i, i], color="#c3c2b7", lw=2, zorder=1)
            ax.scatter(v, i, s=40, color=BLUE if v < 0 else RED, zorder=2)
            ax.text(max(v, 0) + 0.8, i, vi(v, 1, True), va="center", fontsize=7.5, color=INK2)
        ax.axvline(0, color=INK, lw=1)
        ax.set_xlim(-1.5, 22)
        ax.set_title(name)
        ax.grid(axis="x")
        ax.set_yticks(range(len(order)), order)
    fig.supxlabel("MAE so với Naive (%), trung bình 6 bộ đặc trưng; bên trái vạch đen là tốt hơn Naive", fontsize=8.5, color=INK2)
    fig.tight_layout()
    finish(fig, "fig5_methods_vs_naive")


def fig_feature_sets() -> None:
    d = read("g4_feature_sets_by_method").pivot(index="method", columns="fs", values="MAE")
    base = read("g3_methods_residual_36cfg").set_index("method")["MAE"]["Naive"]
    order = ["LSTM", "GRU", "Ridge", "SA-LSTM", "TPE-LSTM", "iTransformer", "Hybrid ARIMA-GRU"]
    data = (d.loc[order, FS_LIST].to_numpy() / base - 1) * 100
    cols = ["FS01\nCu", "FS02\nCu WTI\nAu Ag", "FS03\nWTI Au\nAg", "FS04\nCu Al Sn\nAg Au", "FS05\nAl Sn\nAg Au",
            "FS06\nCu Al Sn\nWTI"]
    fig, ax = plt.subplots(figsize=(7, 3.5))
    heat(ax, data, 30, order, cols)
    finish(fig, "fig6_feature_sets")


def fig_holm() -> None:
    d = read("g6_holm_seven_tests")
    d = d[d["n_configs"] == 24].sort_values("rank")
    names = [f"{r} {OBJ[o]}" for r, o in zip(d["rival"], d["objective"])]
    fig, ax = plt.subplots(figsize=(7, 3.1))
    y = np.arange(len(d))[::-1]
    ax.step(d["holm_threshold"], y, where="mid", color=MUTED, lw=1.5, label="Ngưỡng Holm cho từng hạng")
    ax.axvline(0.05, color=INK, lw=1, ls=(0, (4, 3)), label="Ngưỡng 0,05 khi không hiệu chỉnh")
    ok = (d["p_holm"] < 0.05).to_numpy()
    ax.scatter(d["p"][ok], y[ok], s=55, color=BLUE, zorder=3, label="Có ý nghĩa sau Holm")
    ax.scatter(d["p"][~ok], y[~ok], s=55, color=ORANGE, zorder=3, label="Chưa đủ bằng chứng")
    ax.set_xscale("log")
    ax.set_xlim(3e-8, 2)
    ax.set_yticks(y, names)
    ax.grid(axis="x")
    ax.set_xlabel("p của Wilcoxon, n = 24 (thang log)")
    ax.legend(frameon=False, fontsize=8, loc="lower left", bbox_to_anchor=(0.0, 0.02))
    finish(fig, "fig7_holm")


def fig_windows() -> None:
    d = read("g6_test_windows")
    d["start"], d["end"] = pd.to_datetime(d["start"]), pd.to_datetime(d["end"])
    names = {"expanding": "Expanding", "rolling_756": "Rolling", "recency_weighted": "Recency"}
    labels = {0.8: "80/20", 0.9: "90/10", 0.925: "92,5/7,5", 0.95: "95/5"}
    fig, ax = plt.subplots(figsize=(7, 2.4))
    for i, r in d.iloc[::-1].reset_index(drop=True).iterrows():
        ax.barh(i, r["end"] - r["start"], left=r["start"], height=0.55, color=BLUE)
        ax.text(r["end"] + pd.Timedelta(days=10), i, f"{r['n_days']} phiên", va="center", fontsize=8, color=INK2)
    ax.set_yticks(range(len(d)), [f"{labels[r]} {names[s]}" for r, s in zip(d["ratio"], d["scheme"])][::-1])
    ax.xaxis_date()
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%m/%Y"))
    ax.set_xlim(pd.Timestamp("2024-09-15"), pd.Timestamp("2027-02-15"))
    ax.grid(axis="x")
    finish(fig, "fig8_test_windows")


def fig_pairing() -> None:
    d = read("g6_pairing_ways")
    ways = list(d["way"].unique())[::-1]
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7), sharey=True)
    for ax, (rival, g) in zip(axes, d.groupby("rival", sort=False)):
        g = g.set_index("way").loc[ways]
        p = g["p"].clip(lower=1e-10)
        ax.axvline(0.05, color=INK, lw=1, ls=(0, (4, 3)))
        ax.scatter(p, range(len(ways)), s=45, color=np.where(p < 0.05, BLUE, ORANGE), zorder=3)
        ax.set_xscale("log")
        ax.set_xlim(2e-11, 3)
        ax.set_xticks([1e-10, 1e-6, 1e-2], ["10⁻¹⁰", "10⁻⁶", "0,01"])
        ax.minorticks_off()
        ax.set_yticks(range(len(ways)), ways)
        ax.set_title(rival, fontsize=8.5)
        ax.grid(True)
    fig.supxlabel("p chưa hiệu chỉnh (thang log, p nhỏ hơn 10⁻¹⁰ vẽ tại 10⁻¹⁰); vạch đứt là 0,05", fontsize=8.5, color=INK2)
    fig.tight_layout()
    finish(fig, "fig9_pairing_ways")


def main() -> None:
    FIG.mkdir(exist_ok=True)
    for draw in (fig_direct_residual, fig_sa_tpe_heat, fig_sa_tpe_runs, fig_search, fig_methods, fig_feature_sets, fig_holm,
                 fig_windows, fig_pairing):
        draw()


if __name__ == "__main__":
    main()
