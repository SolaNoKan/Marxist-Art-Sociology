import csv
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import font_manager
from PIL import Image

BASE_DIR = r"."
DATA_DIR = os.path.join(BASE_DIR, "data")
FIG_DIR = os.path.join(BASE_DIR, "paper", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

for fpath in [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\simhei.ttf"]:
    if os.path.exists(fpath):
        font_manager.fontManager.addfont(fpath)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FAF9F6"
plt.rcParams["axes.edgecolor"] = "#333945"
plt.rcParams["axes.linewidth"] = 1.1

CRIMSON = "#C83E37"
GOLD = "#C9932B"
TEAL = "#2E7D6B"
SLATE = "#3A4A5E"
DARK = "#141820"
MUTED = "#5A6577"


def style_ax(ax, grid_axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, axis=grid_axis, linestyle="--", alpha=0.35, color="#B0B8C4")
    ax.tick_params(colors=DARK, labelsize=10)


def fig01_internal_four_stages():
    fig, ax = plt.subplots(figsize=(11, 5.4), dpi=300)
    x = np.linspace(0, 4, 400)
    use_v = np.piecewise(
        x,
        [x < 1, (x >= 1) & (x < 2), (x >= 2) & (x < 3), x >= 3],
        [
            lambda t: 0.92 - 0.35 * (t ** 1.6),
            lambda t: 0.57 - 0.35 * (t - 1),
            lambda t: 0.22 - 0.08 * (t - 2),
            lambda t: 0.14 + 0.84 * ((t - 3) ** 0.75),
        ],
    )
    ex_v = np.piecewise(
        x,
        [x < 1, (x >= 1) & (x < 2), (x >= 2) & (x < 3), x >= 3],
        [
            lambda t: 0.06 + 0.28 * (t ** 1.6),
            lambda t: 0.34 + 0.18 * np.sin(np.pi * (t - 1)) - 0.06 * (t - 1),
            lambda t: 0.28 - 0.14 * (t - 2),
            lambda t: 0.14 * (1 - (t - 3) ** 0.75),
        ],
    )
    sign_v = np.clip(1.0 - use_v - ex_v, 0.0, 1.0)
    total = use_v + ex_v + sign_v
    use_v, ex_v, sign_v = use_v / total, ex_v / total, sign_v / total

    ax.stackplot(
        x,
        use_v * 100,
        ex_v * 100,
        sign_v * 100,
        labels=["使用价值（精神体验与直接效用）", "交换价值（商品市场与理论之秤）", "符号价值（阶级区隔与垄断地租）"],
        colors=[CRIMSON, TEAL, GOLD],
        alpha=0.88,
    )
    for xv in [1, 2, 3]:
        ax.axvline(xv, color=DARK, linestyle="-", linewidth=1.4, alpha=0.8)

    stage_labels = [
        (0.5, "艺术早期阶段\n（大众娱乐：廉价·高效·低门槛）"),
        (1.5, "艺术中期阶段\n（产用分离与理论之秤建构）"),
        (2.5, "艺术晚期阶段\n（巴别塔：符号系统垄断）"),
        (3.5, "共产艺术阶段\n（评估霸权消亡·回归使用价值）"),
    ]
    for sx, stxt in stage_labels:
        ax.text(sx, 105, stxt, ha="center", va="bottom", fontsize=10, fontweight="bold", color=DARK)

    ax.set_xlim(0, 4)
    ax.set_ylim(0, 122)
    ax.set_xticks([0.5, 1.5, 2.5, 3.5])
    ax.set_xticklabels(["Stage I", "Stage II", "Stage III", "Stage IV"], fontsize=10, fontweight="bold")
    ax.set_ylabel("理论支配权重占比示意 (%)", fontsize=11, fontweight="bold", color=DARK)
    ax.set_title("图 1：艺术内部演进的四阶段价值支配模型（理论示意图）", fontsize=13.5, fontweight="bold", pad=16, color=DARK)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.22), ncol=3, frameon=False, fontsize=9.5)
    style_ax(ax, grid_axis="y")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig01_internal_four_stages.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig02_historical_formations_cohorts():
    fig, ax = plt.subplots(figsize=(11.5, 5.8), dpi=300)
    cohorts = [
        ("第一梯队：原始社会起源艺术\n（雕塑、岩画、原始歌谣）", 0.0, 4.2),
        ("第二梯队：奴隶社会分化子分类\n（礼制青铜、神庙建筑、悲剧）", 1.0, 3.2),
        ("第三梯队：封建社会分化子分类\n（教会壁画、宫廷雅乐、骑士文学）", 2.0, 2.2),
        ("第四梯队：资本主义时期新兴媒介\n（摄影、电影、爵士、嘻哈、电子游戏）", 3.0, 1.2),
    ]
    x = np.linspace(0, 5, 500)
    for label, start_x, y_base in cohorts:
        mask = x >= start_x
        xm = x[mask]
        y_low = np.full_like(xm, y_base)
        y_high = y_low + 0.72
        for i in range(len(xm) - 1):
            xi = xm[i]
            if xi < 4.0:
                prog = (xi - start_x) / (4.0 - start_x)
                if prog < 0.25:
                    c = CRIMSON
                elif prog < 0.62:
                    c = TEAL
                else:
                    c = GOLD
            else:
                c = CRIMSON
            ax.fill_between([xm[i], xm[i + 1]], [y_low[i], y_low[i + 1]], [y_high[i], y_high[i + 1]], color=c, alpha=0.86, edgecolor="none")
        ax.plot(xm, y_low, color=DARK, linewidth=0.8)
        ax.plot(xm, y_high, color=DARK, linewidth=0.8)
        ax.text(max(0.08, start_x - 0.05) if start_x == 0 else start_x - 0.06, y_base + 0.36, label,
                ha="left" if start_x == 0 else "right", va="center", fontsize=8.8, fontweight="bold",
                color=DARK, bbox=dict(boxstyle="round,pad=0.25", fc="#FFFFFF", ec="#D0D5DD", alpha=0.92))

    formations = [(0.5, "原始社会"), (1.5, "奴隶社会"), (2.5, "封建社会"), (3.5, "资本主义社会\n(剩余精力扩张与商品化深化)"), (4.5, "共产主义社会\n(回归使用价值)")]
    for xv in [1, 2, 3, 4]:
        ax.axvline(xv, color=DARK, linestyle="--" if xv < 4 else "-", linewidth=1.3, alpha=0.75)
    for fx, ftxt in formations:
        ax.text(fx, 5.08, ftxt, ha="center", va="bottom", fontsize=9.8, fontweight="bold", color=DARK)

    ax.annotate("前资本主义贡赋/礼制分叉\n（从母类剥离为等级子分类）", xy=(1.8, 3.55), xytext=(0.45, 2.25),
                arrowprops=dict(arrowstyle="->", color=DARK, lw=1.2), fontsize=8.8, color=DARK,
                bbox=dict(boxstyle="round,pad=0.25", fc="#FFF8E7", ec=GOLD))

    patches = [
        mpatches.Patch(color=CRIMSON, label="使用价值支配（早期 / 共产）"),
        mpatches.Patch(color=TEAL, label="交换价值 / 礼制秩序支配（中期）"),
        mpatches.Patch(color=GOLD, label="符号价值支配（晚期）"),
    ]
    ax.legend(handles=patches, loc="lower center", bbox_to_anchor=(0.5, -0.14), ncol=3, frameon=False, fontsize=9.5)
    ax.set_xlim(0, 5)
    ax.set_ylim(0.8, 5.65)
    ax.set_yticks([])
    ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
    ax.set_xticklabels(["I", "II", "III", "IV", "V"], fontsize=10, fontweight="bold")
    ax.set_title("图 2：五种社会形态演变中的多梯队艺术价值流转（理论示意图）", fontsize=13.5, fontweight="bold", pad=16, color=DARK)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig02_historical_formations_cohorts.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig03_working_hours():
    years, us, uk, fr, de, old_w, new_w = [], [], [], [], [], [], []
    with open(os.path.join(DATA_DIR, "01_working_hours_huberman_minns_table3.csv"), "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            years.append(int(r["year"]))
            us.append(int(r["us_annual_hours"]))
            uk.append(int(r["uk_annual_hours"]))
            fr.append(int(r["france_annual_hours"]))
            de.append(int(r["germany_annual_hours"]))
            old_w.append(int(r["old_world_weighted"]))
            new_w.append(int(r["new_world_weighted"]))

    fig, ax = plt.subplots(figsize=(11.0, 5.4), dpi=300)
    ax.plot(years, us, marker="o", lw=2.3, color=CRIMSON, label="美国 (3,096 → 1,878 小时, -39.3%)")
    ax.plot(years, uk, marker="s", lw=2.1, color=TEAL, label="英国 (2,755 → 1,653 小时, -40.0%)")
    ax.plot(years, fr, marker="^", lw=2.1, color=GOLD, label="法国 (3,168 → 1,443 小时, -54.5%)")
    ax.plot(years, de, marker="D", lw=2.1, color=SLATE, label="德国 (3,284 → 1,463 小时, -55.5%)")
    ax.plot(years, old_w, linestyle="--", lw=2.0, color="#7C3AED", label="旧大陆人口加权 (3,094 → 1,564 小时, -49.5%)")
    ax.plot(years, new_w, linestyle=":", lw=2.2, color="#0284C7", label="新大陆人口加权 (3,063 → 1,868 小时, -39.0%)")

    ax.axvline(1944, color="#8A94A6", linestyle="-.", lw=1.1)
    ax.text(1945.5, 3340, "1950 起改接 GGDC 人均年工时", fontsize=8.4, color=MUTED)

    ax.annotate("1870 四国范围：2,755–3,284 小时\n2000 四国范围：1,443–1,878 小时\n（降幅 39.3%–55.5%）",
                xy=(1980, 1696), xytext=(1922, 1320),
                arrowprops=dict(arrowstyle="->", color=DARK, lw=1.2), fontsize=9.0, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.32", fc="#FFFFFF", ec=SLATE))

    ax.set_xlim(1866, 2004)
    ax.set_ylim(1200, 3500)
    ax.set_ylabel("年均工作时长（小时）", fontsize=11, fontweight="bold")
    ax.set_title("图 3：1870–2000 年四国及旧/新大陆加权年均工时下降（Huberman & Minns 2007 表 3）", fontsize=12.2, fontweight="bold", pad=12)
    ax.legend(loc="upper right", frameon=True, facecolor="#FFFFFF", fontsize=8.1, ncol=1)
    style_ax(ax, grid_axis="both")
    fig.text(0.01, -0.02, "数据来源：Huberman & Minns (2007), EEH 44(4), Table 3 (p. 548). 1870–1913 为全职生产工人(正体非预测值)；1929/1938 由表1–2扣缺勤推算；1950–2000 为 GGDC 人均工时。", fontsize=8.0, color=MUTED)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig03_working_hours_surplus_energy.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig04_wage_hour_parity():
    labels = [
        "1905\n匹兹堡五分钱影院\n(票价 0.05 美元；假设时薪 0.15–0.25 美元)",
        "1955\n影院门票条件示例\n(参考 1954 普查 0.49 美元；1955 时薪 1.88 美元)",
        "1980\n商业街机投币（单局）\n(投币 0.25 美元；1980 时薪 7.27 美元)",
    ]
    mids = [0.25, 0.261, 0.034]
    yerr_low = [0.25 - 0.20, 0.0, 0.0]
    yerr_high = [0.33 - 0.25, 0.0, 0.0]
    colors = [CRIMSON, TEAL, GOLD]

    fig, ax = plt.subplots(figsize=(10.5, 4.9), dpi=300)
    x = np.arange(len(labels))
    bars = ax.bar(x, mids, color=colors, width=0.45, edgecolor=DARK, linewidth=0.9,
                  yerr=[yerr_low, yerr_high], capsize=7, error_kw={"elinewidth": 1.6, "ecolor": DARK})

    notes = [
        "0.20–0.33 工时\n（12–20 分钟；中点 15 分钟）",
        "约 0.261 工时\n（约 15.6 分钟）",
        "约 0.034 工时\n（约 2.1 分钟）",
    ]
    for b, v, nt, eh in zip(bars, mids, notes, yerr_high):
        ax.text(b.get_x() + b.get_width() / 2, v + eh + 0.018, nt,
                ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=DARK)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.0)
    ax.set_ylim(0, 0.44)
    ax.set_ylabel("单次消费门票折合制造业工时（小时）", fontsize=10.5, fontweight="bold")
    ax.set_title("图 4：新兴大众娱乐单次门票的条件工时负担估算示例（1905 / 1955 / 1980）", fontsize=12.5, fontweight="bold", pad=12)
    style_ax(ax, grid_axis="y")
    fig.text(0.01, -0.02, "注：本图仅度量消费者单次购票支出相对同期制造业工人的条件工时负担，并非边际物理复制劳动（L_copy）。时薪来源：1955 Commerce SCB Table 7 (1.88美元)；1980 BLS Table 23 (7.27美元)。", fontsize=8.0, color=MUTED)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig04_wage_hour_cost_parity.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig05_puzzle_complexity():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.25]})
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("(a) 拼图喻：同尺寸画幅的理论切分权力", fontsize=11.5, fontweight="bold", color=DARK)
    boxes = [(0.4, 5.4, 3.6, 3.6, 2, 5, "早期娱乐：10 片拼图\n（低门槛·无需理论）", TEAL),
             (5.4, 5.4, 3.6, 3.6, 10, 10, "中期艺术：100 片拼图\n（理论之秤介入）", GOLD),
             (2.9, 0.7, 3.6, 3.6, 18, 18, "晚期符号：1000+ 片拼图\n（极高文化资本门槛）", CRIMSON)]
    for x0, y0, w, h, nx, ny, lbl, col in boxes:
        ax1.add_patch(mpatches.Rectangle((x0, y0), w, h, fc="#FAF9F6", ec=col, lw=2.2))
        for i in range(1, nx):
            ax1.plot([x0 + i * w / nx, x0 + i * w / nx], [y0, y0 + h], color=col, lw=0.45, alpha=0.65)
        for j in range(1, ny):
            ax1.plot([x0, x0 + w], [y0 + j * h / ny, y0 + j * h / ny], color=col, lw=0.45, alpha=0.65)
        ax1.text(x0 + w / 2, y0 - 0.32, lbl, ha="center", va="top", fontsize=8.5, fontweight="bold", color=DARK)

    c = np.linspace(0, 100, 300)
    def gauss(x, mu, sig, amp=1.0):
        return amp * np.exp(-0.5 * ((x - mu) / sig) ** 2)

    y_work = gauss(c, 22, 11, 0.88)
    y_mid = gauss(c, 52, 13, 0.92)
    y_elite = gauss(c, 80, 12, 0.96)
    ax2.plot(c, y_work, lw=2.6, color=TEAL, label="非优势群体（低剩余精力存量）")
    ax2.plot(c, y_mid, lw=2.6, color=GOLD, label="文艺新中产（高教育存量 / 低当期闲暇）")
    ax2.plot(c, y_elite, lw=2.6, color=CRIMSON, label="优势阶级（高 $E_{flow} \\times \\phi(K_{cult})$）")
    ax2.fill_between(c, 0, y_work, color=TEAL, alpha=0.12)
    ax2.fill_between(c, 0, y_elite, color=CRIMSON, alpha=0.12)

    ax2.text(22, 0.92, "最适区间 I", ha="center", fontsize=8.8, fontweight="bold", color=TEAL)
    ax2.text(52, 0.96, "最适区间 II", ha="center", fontsize=8.8, fontweight="bold", color=GOLD)
    ax2.text(80, 1.00, "最适区间 III", ha="center", fontsize=8.8, fontweight="bold", color=CRIMSON)
    ax2.annotate("低于最适区 = “无聊浅薄”\n超过最适区 = “晦涩难懂”", xy=(38, 0.25), xytext=(33, 0.42),
                 fontsize=8.5, color=DARK, bbox=dict(boxstyle="round,pad=0.25", fc="#FFFFFF", ec="#CBD5E1"))

    ax2.set_xlim(0, 100)
    ax2.set_ylim(0, 1.12)
    ax2.set_xlabel("艺术作品理论建构复杂度 $C$", fontsize=10, fontweight="bold")
    ax2.set_ylabel("主观精神价值兑现强度（理论示意）", fontsize=10, fontweight="bold")
    ax2.set_title("(b) 有效解码力 $D = E_{flow} \\times \\phi(K_{cult})$ 与最适复杂度区间", fontsize=11.5, fontweight="bold", color=DARK)
    ax2.legend(loc="lower right", frameon=True, facecolor="#FFFFFF", fontsize=8.2)
    style_ax(ax2, grid_axis="both")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig05_puzzle_complexity_decoding_curve.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig06_media_chronology():
    """Horizontal case chronology with separate exact year coordinates for every milestone."""
    media_rows = [
        ("白话小说", [(1605, "1605《堂吉诃德》", "origin", (0, 11)), (1884, "1884《小说的艺术》", "inst", (0, 11))]),
        ("摄影术", [(1839, "1839 达盖尔银版法", "origin", (0, 11)), (1940, "1940 MoMA 摄影部", "inst", (0, 11))]),
        ("电影", [(1895, "1895 卢米埃尔公映", "origin", (-10, 11)), (1935, "1935 MoMA 电影图书馆", "inst", (15, 11))]),
        ("爵士乐", [(1900, "~1900 新奥尔良", "origin", (-28, 12)), (1912, "1912 克莱夫俱乐部(~12年)", "early", (-6, -18)), (1938, "1938 古德曼(~38年)", "inst", (8, 14)), (1945, "1945 伯克利", "inst2", (36, -16))]),
        ("嘻哈音乐", [(1973, "1973 布朗克斯", "origin", (-28, 11)), (2002, "2002 哈佛档案(29年)", "early", (-16, -18)), (2018, "2018 普利策奖(45年)", "inst", (12, 13))]),
        ("电子游戏", [(1971, "1971 Computer Space", "origin", (-60, 14)), (1972, "1972 Pong", "early", (-30, -17)), (2011, "2011 NEA 资助资格", "early", (-12, 14)), (2012, "2012 MoMA 建筑与设计部", "inst", (14, -18))]),
    ]

    fig, ax = plt.subplots(figsize=(12.0, 5.8), dpi=300)
    y_positions = np.arange(len(media_rows))[::-1]

    for y, (name, pts) in zip(y_positions, media_rows):
        xs = [p[0] for p in pts]
        ax.plot([min(xs), max(xs)], [y, y], color="#94A3B8", lw=2.2, zorder=1)
        for yr, lbl, kind, (dx, dy) in pts:
            if kind == "origin":
                col, mk, sz = TEAL, "o", 80
            elif kind == "early":
                col, mk, sz = GOLD, "D", 70
            else:
                col, mk, sz = CRIMSON, "s", 75
            ax.scatter([yr], [y], color=col, marker=mk, s=sz, edgecolor=DARK, zorder=3)
            ax.annotate(lbl, xy=(yr, y), xytext=(dx, dy), textcoords="offset points",
                        ha="center", va="center", fontsize=8.0, fontweight="bold", color=DARK,
                        bbox=dict(boxstyle="round,pad=0.18", fc="#FFFFFF", ec="#CBD5E1", alpha=0.92))

    ax.set_yticks(y_positions)
    ax.set_yticklabels([r[0] for r in media_rows], fontsize=10.5, fontweight="bold")
    ax.set_xlim(1575, 2050)
    ax.set_ylim(-0.75, len(media_rows) - 0.25)
    ax.set_xlabel("公历年份（各节点各自独立坐标标注；不作为统一度量之加速律检验）", fontsize=9.8, fontweight="bold")
    ax.set_title("图 6：代表性媒介从兴起到特定机构认可的多节点案例年表（1605–2018）", fontsize=12.8, fontweight="bold", pad=12)

    patches = [
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=TEAL, markeredgecolor=DARK, markersize=8, label="民间兴起 / 商业首例"),
        plt.Line2D([0], [0], marker="D", color="w", markerfacecolor=GOLD, markeredgecolor=DARK, markersize=7.5, label="过渡商业/早期机构节点（展示端点敏感性）"),
        plt.Line2D([0], [0], marker="s", color="w", markerfacecolor=CRIMSON, markeredgecolor=DARK, markersize=8, label="后续建制/博物馆/奖项里程碑"),
    ]
    ax.legend(handles=patches, loc="lower left", frameon=True, facecolor="#FFFFFF", fontsize=8.4)
    style_ax(ax, grid_axis="x")
    fig.text(0.01, -0.02, "资料来源：Carnegie Hall 档案 (1912/1938)、MoMA 建筑与设计部 (2012) 及馆藏史 (1935/1940)、NEA (2011)、Harvard Hutchins Center (2002)、Pulitzer (2018)、MoMI (1971/1972)。", fontsize=8.0, color=MUTED)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig06_media_institutional_chronology.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig07_goetzmann_econometrics():
    """Two-panel verbatim econometric chart from Goetzmann, Renneboog & Spaenjers (2011) Tables 4 & 5."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.4), dpi=300, gridspec_kw={"width_ratios": [1.18, 1.0]})

    models = [
        "B(1): ΔGDP (N=99, R²=0.04)*",
        "B(2): Δ总收入 (N=97, R²=0.00)*",
        "B(5): ΔTop0.1%总收入 (N=97, R²=0.03)",
        "B(3): ΔTop0.1%份额 (控GDP, N=97, R²=0.14)",
        "B(4): ΔTop0.1%份额 (控总收入, N=97, R²=0.12)",
        "C(1): ΔTop0.1%份额 (控GDP+英股, N=96, R²=0.23)",
        "C(2): ΔTop0.1%份额 (控总收入+英股, N=96, R²=0.23)",
    ]
    coefs = [0.8027, -0.0344, 0.2587, 12.9007, 14.3493, 8.7570, 9.5855]
    ses = [0.6322, 0.1438, 0.1635, 3.3648, 4.1834, 3.8380, 4.1283]
    sigs = ["不显著", "不显著", "不显著", "*** (p<0.01)", "*** (p<0.01)", "** (p<0.05)", "** (p<0.05)"]
    cols = ["#94A3B8", "#94A3B8", "#94A3B8", CRIMSON, CRIMSON, GOLD, GOLD]

    y = np.arange(len(models))[::-1]
    ci95 = [1.96 * s for s in ses]
    ax1.axvline(0, color=DARK, lw=1.1, linestyle="--")
    for yi, c, ci, col, sg in zip(y, coefs, ci95, cols, sigs):
        ax1.errorbar(c, yi, xerr=ci, fmt="o", color=col, ecolor=col, elinewidth=2.1, capsize=4.5, markersize=7.5)
        ax1.text(c, yi + 0.24, f"{c:+.2f} [{sg}]", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=DARK)

    ax1.set_yticks(y)
    ax1.set_yticklabels(models, fontsize=8.2, fontweight="bold")
    ax1.set_xlim(-3.5, 24.5)
    ax1.set_xlabel("OLS 系数与 95% Newey-West 区间（因变量：ΔArt，1908–2005）", fontsize=9.2, fontweight="bold")
    ax1.set_title("(a) 表 4 一阶差分回归：总量不显著 vs. 顶层 0.1% 份额显著", fontsize=10.4, fontweight="bold", color=DARK)
    style_ax(ax1, grid_axis="x")

    vars_b = ["英国股票\n(总回报)", "英国GDP", "英国股票\n(资本增值)", "英国个人\n总收入", "英国Top 0.1%\n真实总收入"]
    traces = [5.6742, 7.2942, 8.2766, 10.1755, 20.2675]
    maxeig = [5.6616, 7.2465, 8.2750, 9.5352, 17.8214]
    y2 = np.arange(len(vars_b))
    h = 0.34
    b_t = ax2.barh(y2 + h / 2, traces, height=h, color=[SLATE, SLATE, SLATE, SLATE, CRIMSON], edgecolor=DARK, lw=0.7, label="Trace 统计量")
    b_m = ax2.barh(y2 - h / 2, maxeig, height=h, color=["#CBD5E1", "#CBD5E1", "#CBD5E1", "#CBD5E1", GOLD], edgecolor=DARK, lw=0.7, label="Max. Eigenval. 统计量")

    ax2.axvline(15.4947, color=TEAL, linestyle="--", lw=1.4, label="Trace 5% 参考线 (15.49)")
    ax2.axvline(19.9371, color=CRIMSON, linestyle=":", lw=1.4, label="Trace 1% 参考线 (19.94)")
    for b, v in zip(b_t, traces):
        tag = f"{v:.2f} ***" if v > 19.9 else f"{v:.2f}"
        ax2.text(v + 0.35, b.get_y() + b.get_height() / 2, tag, va="center", fontsize=8.0, fontweight="bold", color=DARK)
    for b, v in zip(b_m, maxeig):
        tag = f"{v:.2f} **" if v > 15.0 else f"{v:.2f}"
        ax2.text(v + 0.35, b.get_y() + b.get_height() / 2, tag, va="center", fontsize=7.8, color=MUTED if v < 15 else DARK)

    ax2.set_yticks(y2)
    ax2.set_yticklabels(vars_b, fontsize=8.8, fontweight="bold")
    ax2.set_xlim(0, 26.5)
    ax2.set_xlabel("Johansen 统计量（1908–2005 基准无趋势；外生=None）", fontsize=9.2, fontweight="bold")
    ax2.set_title("(b) 表 5 协整检验：基准下仅顶层 0.1% 真实收入显著", fontsize=10.4, fontweight="bold", color=DARK)
    ax2.legend(loc="lower right", frameon=True, facecolor="#FFFFFF", fontsize=7.6)
    style_ax(ax2, grid_axis="x")

    fig.suptitle("图 7：英国顶层 0.1% 收入份额/总收入与艺术品真实价格计量结果（Goetzmann et al., 2011）", fontsize=12.2, fontweight="bold", y=1.02)
    fig.text(0.01, -0.02, "注：*B(1)/B(2) 标准误已据工作论文 p.28 排版错位作编辑重排并在表 2 披露。表 5 原表未印 N 与临界值，5%/1% 为标准无趋势双变量参考线；标准化弹性 +0.4059*** (SE=0.0664)。", fontsize=7.8, color=MUTED)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig07_goetzmann_2011_econometrics.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig08_class_and_platform():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.2), dpi=300)

    edus, bench, museum, classical, opera = [], [], [], [], []
    cn_edu = {
        "All adults": "全成年人\n(总体)",
        "Grade school": "小学",
        "Some high school": "高中未毕业",
        "High school graduate": "高中毕业",
        "Some college": "大学肄业/专科",
        "College graduate": "大学本科",
        "Graduate school": "研究生学历",
    }
    with open(os.path.join(DATA_DIR, "05_nea_2008_sppa_education.csv"), "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            edus.append(cn_edu[r["education_level"]])
            bench.append(float(r["any_benchmark_pct"]))
            museum.append(float(r["art_museum_pct"]))
            classical.append(float(r["classical_music_pct"]))
            opera.append(float(r["opera_pct"]))

    x = np.arange(len(edus))
    w = 0.20
    b0 = ax1.bar(x - 1.5 * w, bench, width=w, color=SLATE, label="任一基准艺术活动 (Fig 3-2)")
    b1 = ax1.bar(x - 0.5 * w, museum, width=w, color=TEAL, label="美术馆/画廊 (Fig 3-14)")
    b2 = ax1.bar(x + 0.5 * w, classical, width=w, color=GOLD, label="古典音乐会 (Fig 3-11)")
    b3 = ax1.bar(x + 1.5 * w, opera, width=w, color=CRIMSON, label="现场歌剧 (Fig 3-11)")
    for b in b0:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}", ha="center", fontsize=6.6, fontweight="bold", color=SLATE)
    for b in b1:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}", ha="center", fontsize=6.6, fontweight="bold", color=TEAL)

    ax1.set_xticks(x)
    ax1.set_xticklabels(edus, fontsize=7.9, rotation=14)
    ax1.set_ylim(0, 76)
    ax1.set_ylabel("美国成年人过去 12 个月参与率 (%)", fontsize=10, fontweight="bold")
    ax1.set_title("(a) 2008 NEA SPPA (Report #49) 全成年人及六档学历参与率", fontsize=10.4, fontweight="bold")
    ax1.legend(loc="upper left", fontsize=7.6)
    style_ax(ax1, grid_axis="y")

    tiers = ["Top 1% 头部艺人", "次高 9% 腰部艺人", "Bottom 90% 长尾艺人"]
    shares = [90.0, 9.4, 0.6]
    cols = [CRIMSON, GOLD, SLATE]
    bars = ax2.bar(tiers, shares, width=0.50, color=cols, edgecolor=DARK, lw=0.8)
    for b, v in zip(bars, shares):
        ax2.text(b.get_x() + b.get_width() / 2, v + 2.0, f"{v:.1f}%", ha="center", fontsize=10.5, fontweight="bold", color=DARK)
    ax2.annotate("样本中近半数艺人的音乐\n合计播放量不足 100 次\n\nMIDiA 2024（362亿美元含扩展权益）：\n三大集团推算残差 ~65% (约235亿美元)\n非三大 29.7% 公布份额 (107亿美元)\n艺人直发约 5.5% (20亿美元)",
                 xy=(0, 90), xytext=(0.56, 38),
                 arrowprops=dict(arrowstyle="->", color=DARK, lw=1.2), fontsize=8.0, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.35", fc="#FFF8E7", ec=GOLD))
    ax2.set_ylim(0, 105)
    ax2.set_ylabel("样本流媒体总播放量占比 (%)", fontsize=10, fontweight="bold")
    ax2.set_title("(b) 流媒体播放量集中度（Alpha Data ~160万艺人）与市场份额", fontsize=10.4, fontweight="bold")
    style_ax(ax2, grid_axis="y")

    fig.suptitle("图 8：受教育程度参与率梯度（2008 NEA SPPA）与流媒体播放量/市场集中度（Alpha Data / MIDiA）", fontsize=11.8, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig08_class_and_platform_pareto.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_contact_sheet():
    names = [
        "fig01_internal_four_stages.png",
        "fig02_historical_formations_cohorts.png",
        "fig03_working_hours_surplus_energy.png",
        "fig04_wage_hour_cost_parity.png",
        "fig05_puzzle_complexity_decoding_curve.png",
        "fig06_media_institutional_chronology.png",
        "fig07_goetzmann_2011_econometrics.png",
        "fig08_class_and_platform_pareto.png",
    ]
    cw, ch = 800, 420
    sheet = Image.new("RGB", (cw * 2, ch * 4), (245, 245, 245))
    for i, nm in enumerate(names):
        im = Image.open(os.path.join(FIG_DIR, nm)).convert("RGB")
        im.thumbnail((cw - 16, ch - 16), Image.Resampling.LANCZOS)
        r, c = i // 2, i % 2
        x0 = c * cw + (cw - im.width) // 2
        y0 = r * ch + (ch - im.height) // 2
        sheet.paste(im, (x0, y0))
    sheet.save(os.path.join(FIG_DIR, "_fig_contact_sheet.png"))


if __name__ == "__main__":
    fig01_internal_four_stages()
    fig02_historical_formations_cohorts()
    fig03_working_hours()
    fig04_wage_hour_parity()
    fig05_puzzle_complexity()
    fig06_media_chronology()
    fig07_goetzmann_econometrics()
    fig08_class_and_platform()
    make_contact_sheet()
    print("Generated all 8 revised paper figures + contact sheet.")
