import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import math
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# ── Cyrillic font for matplotlib (DejaVu Sans ships with matplotlib) ───────────
plt.rcParams["font.family"] = "DejaVu Sans"

# ── ANSI-цвета для терминала ───────────────────────────────────────────────────
R    = "\033[91m"
G    = "\033[92m"
Y    = "\033[93m"
M    = "\033[95m"
C    = "\033[96m"
W    = "\033[97m"
DIM  = "\033[2m"
BOLD = "\033[1m"
RST  = "\033[0m"

# ── Цвета для matplotlib (hex, никогда не смешивать с ANSI) ───────────────────
PLT_RED    = "#f78166"
PLT_GREEN  = "#3fb950"
PLT_BLUE   = "#58a6ff"
PLT_PURPLE = "#d2a8ff"
DARK_BG    = "#0d1117"
GRID_COL   = "#21262d"
TEXT_COL   = "#c9d1d9"


def typewrite(text: str, delay: float = 0.010) -> None:
    """Эффект печатной машинки — посимвольный вывод."""
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()


def banner() -> None:
    """ASCII-баннер при запуске."""
    lines = [
        f"{C}╔══════════════════════════════════════════════════════════╗{RST}",
        f"{C}║{BOLD}{W}          S I M P L E   A N A L Y S I S   v1.0           {RST}{C}║{RST}",
        f"{C}║{DIM}{W}     МУ им. С.Ю. Витте  ·  Практика 25.05–07.06.2026    {RST}{C}║{RST}",
        f"{C}╚══════════════════════════════════════════════════════════╝{RST}",
    ]
    for line in lines:
        typewrite(line, delay=0.004)
    print()


def section(title: str) -> None:
    """Цветной разделитель секций."""
    bar = "─" * (len(title) + 4)
    print(f"\n{M}┌{bar}┐{RST}")
    print(f"{M}│{RST}  {BOLD}{Y}{title}{RST}  {M}│{RST}")
    print(f"{M}└{bar}┘{RST}")


def stat_row(label: str, value, color: str = W) -> None:
    """Строка статистики с точечным заполнением."""
    dots = "." * max(1, 40 - len(label))
    print(f"  {DIM}{label}{RST} {DIM}{dots}{RST} {color}{BOLD}{value}{RST}")


def math_round_to_hundred(x: float) -> int:
    """
    Округление до сотен по математическому правилу:
    .5 всегда в большую сторону (не банковское).
    Формула: floor(x / 100 + 0.5) * 100
    """
    return int(math.floor(x / 100.0 + 0.5)) * 100


def apply_dark_style(ax) -> None:
    """Применить тёмную тему к переданному объекту Axes."""
    ax.set_facecolor(DARK_BG)
    ax.tick_params(colors=TEXT_COL)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRID_COL)
    ax.grid(color=GRID_COL, linewidth=0.5, zorder=0)


# ══════════════════════════════════════════════════════════════════════════════
#  ГЛАВНАЯ ПРОГРАММА
# ══════════════════════════════════════════════════════════════════════════════

banner()

# ── 1. Генерация набора данных ────────────────────────────────────────────────
section("ШАГ 1 · Генерация набора данных")

rng = np.random.default_rng(seed=42)
raw = rng.integers(low=-10_000, high=10_001, size=1_000)
series = pd.Series(raw, name="значения")

typewrite(f"  {G}✔  Series создан:{RST}  1 000 целых чисел  |  диапазон [-10 000 … 10 000]", 0.006)

# ── 2. Числовые характеристики ────────────────────────────────────────────────
section("ШАГ 2 · Числовые характеристики")

minimum   = series.min()
maximum   = series.max()
total     = series.sum()
std_dev   = series.std()
dup_count = int(series.duplicated(keep=False).sum())

stat_row("Минимальное значение",          f"{minimum:>10,}",   R)
stat_row("Максимальное значение",         f"{maximum:>10,}",   G)
stat_row("Сумма всех значений",           f"{total:>10,}",     C)
stat_row("Среднеквадратическое откл. (σ)", f"{std_dev:>10.4f}", Y)
stat_row("Элементов с повторами",         f"{dup_count:>10,}", M)

# ── 3. График 1 — Линейный график ─────────────────────────────────────────────
section("ШАГ 3а · Линейный график")

idx_min = int(series.idxmin())
idx_max = int(series.idxmax())

fig1, ax1 = plt.subplots(figsize=(14, 5), facecolor=DARK_BG)
fig1.suptitle("Линейный график — 1 000 случайных значений",
              color=TEXT_COL, fontsize=14, fontweight="bold")

ax1.plot(series.values, color=PLT_BLUE, linewidth=0.7, alpha=0.85, zorder=3)
ax1.axhline(0, color=PLT_RED, linewidth=0.8, linestyle="--", alpha=0.45, label="ноль")
ax1.scatter(idx_min, minimum, color=PLT_RED,   s=60, zorder=5, label=f"мин = {minimum:,}")
ax1.scatter(idx_max, maximum, color=PLT_GREEN, s=60, zorder=5, label=f"макс = {maximum:,}")

ax1.set_xlabel("Индекс",    color=TEXT_COL, fontsize=10)
ax1.set_ylabel("Значение",  color=TEXT_COL, fontsize=10)
ax1.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v):,}"))
ax1.legend(facecolor=DARK_BG, edgecolor=GRID_COL, labelcolor=TEXT_COL, fontsize=9)
apply_dark_style(ax1)

fig1.tight_layout()
plt.savefig("fig1_linechart.png", dpi=130, bbox_inches="tight", facecolor=DARK_BG)
typewrite(f"  {G}✔  fig1_linechart.png сохранён{RST}", 0.006)

# ── 4. График 2 — Гистограмма ─────────────────────────────────────────────────
section("ШАГ 3б · Гистограмма (округление до сотен)")

rounded = series.apply(math_round_to_hundred)
freq = rounded.value_counts().sort_index()
max_h = freq.max()

fig2, ax2 = plt.subplots(figsize=(14, 5), facecolor=DARK_BG)
fig2.suptitle("Гистограмма — значения, округлённые до сотен (математическое правило)",
              color=TEXT_COL, fontsize=13, fontweight="bold")

bars = ax2.bar(freq.index, freq.values, width=85,
               color=PLT_RED, edgecolor=DARK_BG, linewidth=0.4, zorder=3)
for bar in bars:
    ratio = bar.get_height() / max_h
    bar.set_alpha(0.35 + 0.65 * ratio)   # яркость пропорциональна высоте

ax2.set_xlabel("Округлённое значение", color=TEXT_COL, fontsize=10)
ax2.set_ylabel("Частота",             color=TEXT_COL, fontsize=10)
ax2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v):,}"))
apply_dark_style(ax2)
ax2.grid(axis="y", color=GRID_COL, linewidth=0.5, zorder=0)
ax2.grid(axis="x", visible=False)

fig2.tight_layout()
plt.savefig("fig2_histogram.png", dpi=130, bbox_inches="tight", facecolor=DARK_BG)
typewrite(f"  {G}✔  fig2_histogram.png сохранён{RST}", 0.006)

# ── 5. Формирование DataFrame ─────────────────────────────────────────────────
section("ШАГ 4 · Формирование DataFrame")

df = pd.DataFrame({"исходные": series.values})
df["по_возрастанию"]  = np.sort(series.values)
df["по_убыванию"]     = np.sort(series.values)[::-1]

typewrite(f"  {G}✔  DataFrame сформирован: размер {df.shape}{RST}", 0.006)
print()
print(f"  {C}{'─'*56}{RST}")
print(f"  {C}{'#':>5}  {'исходные':>10}  {'↑ возраст.':>12}  {'↓ убываний':>12}{RST}")
print(f"  {C}{'─'*56}{RST}")
for i, row in pd.concat([df.head(5), df.tail(5)]).iterrows():
    print(f"  {DIM}{i:>5}{RST}  {W}{int(row['исходные']):>10,}{RST}  "
          f"{G}{int(row['по_возрастанию']):>12,}{RST}  "
          f"{R}{int(row['по_убыванию']):>12,}{RST}")
    if i == 4:
        print(f"  {DIM}{'···':>5}{'···':>13}{'···':>14}{'···':>14}{RST}")
print(f"  {C}{'─'*56}{RST}")

# ── 6. График 3 — Два отсортированных ряда ───────────────────────────────────
section("ШАГ 5 · График: возрастание и убывание")

fig3, ax3 = plt.subplots(figsize=(14, 6), facecolor=DARK_BG)
fig3.suptitle("Отсортированные значения — по возрастанию и убыванию",
              color=TEXT_COL, fontsize=13, fontweight="bold")

x = np.arange(len(df))

# заливка между кривыми для визуальной глубины
ax3.fill_between(x, df["по_возрастанию"], df["по_убыванию"],
                 color=PLT_BLUE, alpha=0.07, zorder=1)

line_asc,  = ax3.plot(x, df["по_возрастанию"], color=PLT_GREEN, linewidth=1.8,
                      label="По возрастанию ↑", zorder=3)
line_desc, = ax3.plot(x, df["по_убыванию"],    color=PLT_RED,   linewidth=1.8,
                      label="По убыванию ↓",   zorder=3)

# вертикальная отметка в точке пересечения кривых (~медиана)
mid = len(df) // 2
ax3.axvline(mid, color=PLT_PURPLE, linewidth=0.9, linestyle=":", alpha=0.7)
ax3.text(mid + 10, df["по_возрастанию"].iloc[mid],
         "  зона медианы", color=PLT_PURPLE, fontsize=8, va="center")

ax3.set_xlabel("Ранг (индекс)", color=TEXT_COL, fontsize=10)
ax3.set_ylabel("Значение",      color=TEXT_COL, fontsize=10)
ax3.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v):,}"))
ax3.legend(handles=[line_asc, line_desc],
           facecolor=DARK_BG, edgecolor=GRID_COL,
           labelcolor=TEXT_COL, fontsize=10, loc="center left")
apply_dark_style(ax3)

fig3.tight_layout()
plt.savefig("fig3_sorted.png", dpi=130, bbox_inches="tight", facecolor=DARK_BG)
typewrite(f"  {G}✔  fig3_sorted.png сохранён{RST}", 0.006)

# ── 7. Итоговая сводка ────────────────────────────────────────────────────────
section("ИТОГ")
print(f"""
  {C}╭────────────────────────────────────────────────╮{RST}
  {C}│{RST}  {BOLD}Набор данных{RST}   1 000 целых чисел [-10k, 10k]  {C}│{RST}
  {C}│{RST}  {BOLD}Минимум{RST}        {R}{minimum:>10,}{RST}                     {C}│{RST}
  {C}│{RST}  {BOLD}Максимум{RST}       {G}{maximum:>10,}{RST}                     {C}│{RST}
  {C}│{RST}  {BOLD}Сумма{RST}          {Y}{total:>10,}{RST}                     {C}│{RST}
  {C}│{RST}  {BOLD}СКО (σ){RST}        {M}{std_dev:>10.2f}{RST}                     {C}│{RST}
  {C}│{RST}  {BOLD}Элем. с повторами{RST} {W}{dup_count:>6,}{RST}                      {C}│{RST}
  {C}│{RST}  {BOLD}Графики{RST}        fig1_linechart.png             {C}│{RST}
  {C}│{RST}               fig2_histogram.png               {C}│{RST}
  {C}│{RST}               fig3_sorted.png                  {C}│{RST}
  {C}╰────────────────────────────────────────────────╯{RST}
""")

plt.show()
