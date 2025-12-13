import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import math
from typing import Dict, Tuple

# ---------- ДАННЫЕ ----------
center = "Как снизить стресс"

branches = {
    "Методики\nосознанности": {
        "color": "#f5c542",
        "items": ["Медитация", "Глубокое\nдыхание", "Визуализация"]
    },
    "Здоровый\nобраз жизни": {
        "color": "#f28c28",
        "items": ["Сбалансированное\nпитание", "Гигиена сна", "Ограничение\nкофеина"]
    },
    "Физическая\nактивность": {
        "color": "#4cd964",
        "items": ["Йога", "Прогулки", "Танцы"]
    },
    "Социальная\nподдержка": {
        "color": "#4aa3ff",
        "items": ["Общение\nс друзьями", "Группы\nпо интересам", "Проф.\nпомощь"]
    },
    "Досуг": {
        "color": "#5dd39e",
        "items": ["Чтение", "Искусство\nи ремесло"]
    }
}

# ---------- ПОЗИЦИИ ----------
pos: Dict[str, Tuple[float, float]] = {}
pos[center] = (0.0, 0.0)

R1, R2 = 4.0, 7.0
step = 2 * math.pi / len(branches)

for i, (b, data) in enumerate(branches.items()):
    angle = i * step
    bx, by = R1 * math.cos(angle), R1 * math.sin(angle)
    pos[b] = (bx, by)

    sub_step = step / (len(data["items"]) + 1)
    for j, item in enumerate(data["items"]):
        a = angle - step / 2 + (j + 1) * sub_step
        pos[item] = (R2 * math.cos(a), R2 * math.sin(a))

# ---------- ФУНКЦИЯ РИСОВАНИЯ БЛОКА ----------
def draw_box(ax, x, y, text, edge_color):
    txt = ax.text(
        x, y, text,
        ha="center", va="center",
        fontsize=10, color="black", wrap=True
    )

    ax.figure.canvas.draw()
    bbox = txt.get_window_extent(renderer=ax.figure.canvas.get_renderer())
    bbox = bbox.transformed(ax.transData.inverted())

    pad_x, pad_y = 0.25, 0.18
    width = bbox.width + pad_x
    height = bbox.height + pad_y

    rect = FancyBboxPatch(
        (x - width / 2, y - height / 2),
        width, height,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        linewidth=1.5,
        edgecolor=edge_color,
        facecolor="white",
        zorder=txt.get_zorder() - 1
    )

    ax.add_patch(rect)

# ---------- ОТРИСОВКА ----------
fig, ax = plt.subplots(figsize=(16, 9))
ax.set_facecolor("white")

# Линии
for b, data in branches.items():
    ax.plot(
        [pos[center][0], pos[b][0]],
        [pos[center][1], pos[b][1]],
        color=data["color"], linewidth=2
    )
    for item in data["items"]:
        ax.plot(
            [pos[b][0], pos[item][0]],
            [pos[b][1], pos[item][1]],
            color=data["color"], linewidth=1.5
        )

# Блоки
draw_box(ax, *pos[center], center, "black")

for b, data in branches.items():
    draw_box(ax, *pos[b], b, data["color"])
    for item in data["items"]:
        draw_box(ax, *pos[item], item, data["color"])

ax.set_title("Интеллект-карта: Как снизить стресс", fontsize=16)
ax.axis("off")
plt.show()
