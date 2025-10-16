#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Десктоп приложение (Tkinter) — продукционная система по теме "Водные животные".
Исправлённая версия: убраны некорректные параметры padx/pady у ttk.Frame,
добавлены проверки на None перед обращениями к графу/узлам и до вызовов строковых методов.
"""

from typing import Optional
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText
from PIL import Image, ImageTk
import networkx as nx, subprocess, json, random, math, os

# Классы Rule и ProductionSystem
class Rule:
    def __init__(self, name, antecedents, consequents, description=""):
        self.name = name
        self.antecedents = list(antecedents)
        self.consequents = list(consequents)
        self.description = description

    def to_dict(self):
        return {
            "name": self.name,
            "antecedents": self.antecedents,
            "consequents": self.consequents,
            "description": self.description,
        }

    @staticmethod
    def from_dict(d):
        return Rule(d["name"], d["antecedents"], d["consequents"], d.get("description", ""))


class ProductionSystem:
    def __init__(self, rules):
        self.rules = list(rules)

    def forward_chain(self, initial_facts):
        facts = set(initial_facts)
        applied = []
        changed = True
        while changed:
            changed = False
            for r in self.rules:
                if set(r.antecedents).issubset(facts) and not set(r.consequents).issubset(facts):
                    facts |= set(r.consequents)
                    applied.append(r.name)
                    changed = True
        return facts, applied

    def backward_chain(self, goal, known_facts):
        known = set(known_facts)
        proof = []

        def prove(g, visited):
            if g in known:
                proof.append(f"Факт '{g}' уже известен.")
                return True
            if g in visited:
                proof.append(f"Зацикливание при попытке доказать '{g}'")
                return False
            candidate = [r for r in self.rules if g in r.consequents]
            if not candidate:
                proof.append(f"Нет правила, выводящего '{g}', и он не в фактах.")
                return False
            visited.add(g)
            for r in candidate:
                proof.append(f"Проверяем правило {r.name}: ЕСЛИ {r.antecedents} ТО {r.consequents}")
                ok_all = True
                for a in r.antecedents:
                    if not prove(a, visited):
                        ok_all = False
                        proof.append(f"Не доказана предпосылка {a} для правила {r.name}")
                        break
                if ok_all:
                    proof.append(f"Правило {r.name} применимо -> добавляем {r.consequents} и подтверждаем {g}")
                    known.update(r.consequents)
                    return True
            visited.remove(g)
            return False

        res = prove(goal, set())
        return res, proof


# Layout: попробуем использовать graphviz (pygraphviz/pydot/dot), иначе spring_layout
def try_graphviz_layout(G):
    try:
        pos = nx.nx_agraph.graphviz_layout(G, prog="dot")
        return pos, "pygraphviz"
    except Exception:
        pass
    try:
        pos = nx.nx_pydot.graphviz_layout(G, prog="dot")
        return pos, "pydot"
    except Exception:
        pass
    try:
        dot = nx.nx_pydot.to_pydot(G).to_string()
        p = subprocess.run(["dot", "-Tplain"], input=dot.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        out = p.stdout.decode("utf-8").splitlines()
        pos = {}
        for line in out:
            parts = line.split()
            if parts and parts[0] == "node":
                name = parts[1]
                x = float(parts[2])
                y = float(parts[3])
                pos[name] = (x, y)
        if pos:
            return pos, "dot-subproc"
    except Exception:
        pass
    pos = nx.spring_layout(G, seed=42)
    return pos, "spring"


def build_graph_and_layout(rules, use_graphviz=True):
    """
    Построить directed graph и вычислить layout.
    Поддерживает либо список объектов Rule, либо список dict-ов (как из to_dict()).
    Возвращает (G, pos) — граф networkx и словарь позиций (нормализованные 0..1).
    """
    G = nx.DiGraph()

    # Поддержка обоих форматов правил: dict или объект с атрибутами
    for r in rules:
        if isinstance(r, dict):
            name = r.get("name")
            ants = r.get("antecedents", []) or []
            cons = r.get("consequents", []) or []
            desc = r.get("description", "") or ""
        else:
            # предполагаем, что это объект Rule
            name = getattr(r, "name", None)
            ants = getattr(r, "antecedents", []) or []
            cons = getattr(r, "consequents", []) or []
            desc = getattr(r, "description", "") or ""

        if not name:
            # если правило некорректно — пропускаем (можно логировать)
            continue

        rn = f"[{name}]"
        G.add_node(rn, kind="rule", text=f"{name}\n{desc}")

        for a in ants:
            if a is None:
                continue
            G.add_node(a, kind="fact", text=str(a))
            G.add_edge(a, rn)

        for c in cons:
            if c is None:
                continue
            G.add_node(c, kind="fact", text=str(c))
            G.add_edge(rn, c)

    # Вычисляем layout: сначала пробуем graphviz, иначе fallback spring
    if use_graphviz:
        try:
            pos, _method = try_graphviz_layout(G)
        except Exception:
            pos = nx.spring_layout(G, seed=42)
    else:
        pos = nx.spring_layout(G, seed=42)

    # Нормализация координат в 0..1
    if pos:
        for k, v in list(pos.items()):
            if not isinstance(v, tuple):
                pos[k] = tuple(v)
        xs = [p[0] for p in pos.values()]
        ys = [p[1] for p in pos.values()]
        minx, maxx = min(xs), max(xs)
        miny, maxy = min(ys), max(ys)
        spanx = maxx - minx if maxx > minx else 1.0
        spany = maxy - miny if maxy > miny else 1.0
        for n in pos:
            pos[n] = ((pos[n][0] - minx) / spanx, (pos[n][1] - miny) / spany)
    else:
        pos = {}

    return G, pos



# Основное приложение
class App:
    def __init__(self, root):
        self.root = root
        root.title("Продукционная система — Водные животные")

        # типовой hint для Pylance
        self.G: Optional[nx.DiGraph] = None

        # начальные правила
        self.rules = [Rule.from_dict(d) for d in [
            {"name":"R1","antecedents":["живет_в_воде","имеет_жабры"],"consequents":["является_рыбой"],"description":"Живёт в воде + жабры -> рыба"},
            {"name":"R2","antecedents":["является_рыбой","имеет_хрящевой_скелет"],"consequents":["является_акулой"],"description":"Рыба + хрящевой скелет -> акула"},
            {"name":"R3","antecedents":["живет_в_воде","теплокровное","имеет_млечные_железы"],"consequents":["является_морским_млекопитающим"],"description":"Тёплокровное водное млекопитающее -> морское млекопитающее"},
            {"name":"R4","antecedents":["является_морским_млекопитающим","имеет_жир","имеет_ласты"],"consequents":["является_китом"],"description":"Морское млекопитающее + жир + ласты -> кит"},
            {"name":"R5","antecedents":["живет_в_воде","имеет_щупальца","головоногое"],"consequents":["является_осьминогом"],"description":"Живёт в воде + щупальца + головоногое -> осьминог"}
        ]]

        # UI layout — используем padding у ttk.Frame (не padx/pady)
        left = ttk.Frame(root, padding=(6, 6))
        left.grid(row=0, column=0, sticky="ns")
        right = ttk.Frame(root, padding=(6, 6))
        right.grid(row=0, column=1, sticky="nsew")
        root.columnconfigure(1, weight=1)
        root.rowconfigure(0, weight=1)

        ttk.Label(left, text="Исходные факты (по одному в строке):").pack(anchor="w")
        
        # Фрейм для кнопок управления фактами
        facts_buttons_frame = ttk.Frame(left)
        facts_buttons_frame.pack(fill="x", pady=(0, 5))
        
        ttk.Button(facts_buttons_frame, text="Добавить факт", command=self.add_fact).pack(side="left", fill="x", expand=True, padx=(0, 2))
        ttk.Button(facts_buttons_frame, text="Очистить факты", command=self.clear_facts).pack(side="left", fill="x", expand=True, padx=(2, 0))
        
        self.facts_txt = ScrolledText(left, width=30, height=8)
        self.facts_txt.pack()
        self.facts_txt.insert("1.0", "живет_в_воде\nимеет_жабры")

        ttk.Label(left, text="Режим вывода:").pack(anchor="w", pady=(6, 0))
        ttk.Button(left, text="Прямой", command=self.run_forward).pack(fill="x", pady=3)
        ttk.Button(left, text="Обратный", command=self.run_backward).pack(fill="x")

        ttk.Label(left, text="Цель:").pack(anchor="w", pady=(6, 0))
        self.goal_entry = ttk.Entry(left)
        self.goal_entry.pack(fill="x")

        ttk.Separator(left, orient="horizontal").pack(fill="x", pady=6)
        ttk.Button(left, text="Добавить правило", command=self.add_rule_dialog).pack(fill="x", pady=2)
        ttk.Button(left, text="Сохранить правила...", command=self.save_rules).pack(fill="x", pady=2)
        ttk.Button(left, text="Загрузить правила...", command=self.load_rules).pack(fill="x", pady=2)
        ttk.Button(left, text="Пересчитать расположение", command=lambda: self.redraw(use_graphviz=True)).pack(fill="x", pady=2)
        ttk.Button(left, text="Сброс позиций", command=lambda: self.redraw(use_graphviz=False)).pack(fill="x", pady=2)

        # панель справа: canvas + лог
        self.canvas = tk.Canvas(right, bg="white")
        self.canvas.pack(fill="both", expand=True)
        self.log = ScrolledText(right, height=10)
        self.log.pack(fill="x")

        # интерактивное состояние
        self.pos = {}
        self.node_items = {}
        self.dragging = None
        self.drag_offset = (0, 0)
        # drag-to-connect state
        self.connecting = False
        self.connect_src = None
        self.temp_line = None

        # бинды
        self.canvas.bind("<ButtonPress-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Button-3>", self.on_right_click)

        self.redraw(use_graphviz=True)
        # instruction popup once
        messagebox.showinfo(
            "Инструкция",
            "Чтобы создать связь: удерживайте клавишу Shift и тяните мышью от одного узла к другому.\n\n"
            "Факт -> Правило: факт добавится в предпосылки правила.\nПравило -> Факт: факт добавится в заключения правила."
        )

    # Новые методы для управления фактами
    def add_fact(self):
        """Добавить новый факт в список исходных фактов"""
        fact = simpledialog.askstring("Добавить факт", "Введите новый факт:")
        if fact and fact.strip():
            self.facts_txt.insert("end", f"\n{fact.strip()}")
    
    def clear_facts(self):
        """Очистить список исходных фактов"""
        if messagebox.askyesno("Очистка", "Вы уверены, что хотите очистить все факты?"):
            self.facts_txt.delete("1.0", "end")

    # диалоги для правил
    def add_rule_dialog(self):
        dlg = RuleDialog(self.root)
        if dlg.result:
            self.rules.append(Rule(dlg.result["name"], dlg.result["ants"], dlg.result["cons"], dlg.result["desc"]))
            self.redraw(use_graphviz=True)

    def save_rules(self):
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON","*.json")])
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in self.rules], f, ensure_ascii=False, indent=2)
        messagebox.showinfo("Сохранено", f"Правила сохранены в {path}")

    def load_rules(self):
        path = filedialog.askopenfilename(filetypes=[("JSON","*.json")])
        if not path:
            return
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.rules = [Rule.from_dict(d) for d in data]
        self.redraw(use_graphviz=True)

    # запуск вывода
    def run_forward(self):
        facts = [s.strip() for s in self.facts_txt.get("1.0", "end").splitlines() if s.strip()]
        prod = ProductionSystem(self.rules)
        facts_after, applied = prod.forward_chain(facts)
        self.log.delete("1.0", "end")
        self.log.insert("end", "Исходные факты: " + ", ".join(facts) + "\n")
        self.log.insert("end", "Выведенные факты: " + ", ".join(sorted(facts_after)) + "\n")
        self.log.insert("end", "Применённые правила: " + " -> ".join(applied) + "\n")

    def run_backward(self):
        goal = (self.goal_entry.get() or "").strip()
        if not goal:
            messagebox.showwarning("Цель", "Введите цель для обратного вывода")
            return
        facts = [s.strip() for s in self.facts_txt.get("1.0", "end").splitlines() if s.strip()]
        prod = ProductionSystem(self.rules)
        res, proof = prod.backward_chain(goal, facts)
        self.log.delete("1.0", "end")
        if res:
            self.log.insert("end", f"Цель '{goal}' доказана.\n")
        else:
            self.log.insert("end", f"Цель '{goal}' НЕ доказана.\n")
        self.log.insert("end", "\nШаги доказательства:\n")
        for p in proof:
            self.log.insert("end", "- " + p + "\n")

    # перерисовка графа
    def redraw(self, use_graphviz=True):
        rules_s = [r.to_dict() for r in self.rules]
        self.G, pos = build_graph_and_layout(rules_s, use_graphviz=use_graphviz)
        self.pos = pos or {}
        self.node_items.clear()
        self.canvas.delete("all")
        self.draw_graph()

    def draw_graph(self):
        # защита: если графа нет, выйти
        if self.G is None:
            return

        self.canvas.delete("all")
        w = self.canvas.winfo_width() or 1000
        h = self.canvas.winfo_height() or 700
        node_sizes = {}

        # безопасный проход по узлам
        for n, d in self.G.nodes(data=True):
            text = d.get("text", "")
            lines = text.split("\n")
            maxlen = max((len(l) for l in lines), default=1)
            pw = max(60, 7 * maxlen)
            ph = max(24, 14 * max(1, len(lines)))
            node_sizes[n] = (pw, ph)

        for n, d in self.G.nodes(data=True):
            nxn, nyn = self.pos.get(n, (0.5, 0.5))
            x = int(nxn * (w - 40) + 20)
            y = int((1 - nyn) * (h - 40) + 20)
            pw, ph = node_sizes[n]
            left, top, right, bottom = x - pw // 2, y - ph // 2, x + pw // 2, y + ph // 2
            if d.get("kind") == "rule":
                shape = self.canvas.create_rectangle(left, top, right, bottom, fill="white", outline="black", width=1, tags=("node",))
            else:
                shape = self.canvas.create_oval(left, top, right, bottom, fill="white", outline="black", width=1, tags=("node",))
            text_id = self.canvas.create_text(x, y, text=d.get("text", ""), font=("Arial", 10), width=pw - 8, tags=("node_text",))
            self.node_items[n] = {"shape": shape, "text": text_id, "bbox": (left, top, right, bottom)}

        # edges below nodes — безопасно: проверим наличие edges
        if hasattr(self.G, "edges"):
            for u, v in self.G.edges():
                if u in self.node_items and v in self.node_items:
                    ubox = self.node_items[u]["bbox"]
                    vbox = self.node_items[v]["bbox"]
                    x1 = (ubox[0] + ubox[2]) // 2
                    y1 = (ubox[1] + ubox[3]) // 2
                    x2 = (vbox[0] + vbox[2]) // 2
                    y2 = (vbox[1] + vbox[3]) // 2
                    line = self.canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, width=1)
                    self.canvas.tag_lower(line)

    def find_node_at(self, event):
        x, y = event.x, event.y
        for n, info in self.node_items.items():
            l, t, r, b = info["bbox"]
            if l <= x <= r and t <= y <= b:
                return n
        return None

    # обработчики мыши (поддержка перетаскивания и drag-to-connect с Shift)
    def on_click(self, event):
        node = self.find_node_at(event)
        shift_pressed = (event.state & 0x0001) != 0  # Shift в Tk имеет бит 0x0001
        if node and shift_pressed:
            # начинаем соединение
            self.connecting = True
            self.connect_src = node
            # создаём временную линию, начальная точка центр источника
            bbox = self.node_items.get(node, {}).get("bbox")
            if bbox:
                x = (bbox[0] + bbox[2]) // 2
                y = (bbox[1] + bbox[3]) // 2
                self.temp_line = self.canvas.create_line(x, y, event.x, event.y, dash=(4, 2), fill="red", width=2)
        elif node:
            # обычное перетаскивание узла
            self.dragging = node
            info = self.node_items.get(node)
            if info:
                l, t, r, b = info["bbox"]
                self.drag_offset = (event.x - (l + r) / 2, event.y - (t + b) / 2)
        else:
            self.dragging = None

    def on_drag(self, event):
        if self.connecting and self.temp_line and self.connect_src:
            bbox = self.node_items.get(self.connect_src, {}).get("bbox")
            if bbox:
                x = (bbox[0] + bbox[2]) // 2
                y = (bbox[1] + bbox[3]) // 2
                self.canvas.coords(self.temp_line, x, y, event.x, event.y)
            return
        if not self.dragging:
            return
        node = self.dragging
        dx, dy = self.drag_offset
        cx = event.x - dx
        cy = event.y - dy
        info = self.node_items.get(node)
        if not info:
            return
        l, t, r, b = info["bbox"]
        w = r - l
        h = b - t
        left, top, right, bottom = int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)
        self.node_items[node]["bbox"] = (left, top, right, bottom)
        self.canvas.coords(self.node_items[node]["shape"], left, top, right, bottom)
        self.canvas.coords(self.node_items[node]["text"], cx, cy)
        wcan = self.canvas.winfo_width() or 1000
        hcan = self.canvas.winfo_height() or 700
        normx = (cx - 20) / (wcan - 40)
        normy = 1 - ((cy - 20) / (hcan - 40))
        self.pos[node] = (normx, normy)
        self.redraw_edges()

    def on_release(self, event):
        if self.connecting and self.temp_line:
            # determine target node
            target = self.find_node_at(event)
            src = self.connect_src
            # cleanup temp line and states
            if self.temp_line:
                self.canvas.delete(self.temp_line)
            self.temp_line = None
            self.connecting = False
            self.connect_src = None

            if not src or not target:
                messagebox.showinfo("Связь", "Не найден целевой узел. Связь не создана.")
                return
            if src == target:
                messagebox.showinfo("Связь", "Нельзя связать узел сам с собой.")
                return

            # безопасно проверяем типы/значения
            src_is_rule = isinstance(src, str) and src.startswith("[") and src.endswith("]")
            target_is_rule = isinstance(target, str) and target.startswith("[") and target.endswith("]")

            # факт -> правило  (добавляем antecedent)
            if (not src_is_rule) and target_is_rule:
                rulename = target.strip("[]")
                for r in self.rules:
                    if r.name == rulename:
                        if src not in r.antecedents:
                            r.antecedents.append(src)
                            messagebox.showinfo("Связь", f"Факт '{src}' добавлен в предпосылки правила {rulename}.")
                        else:
                            messagebox.showinfo("Связь", f"Факт '{src}' уже там.")
                        break
                self.redraw(use_graphviz=False)
                return

            # правило -> факт (добавляем consequent)
            if src_is_rule and (not target_is_rule):
                rulename = src.strip("[]")
                for r in self.rules:
                    if r.name == rulename:
                        if target not in r.consequents:
                            r.consequents.append(target)
                            messagebox.showinfo("Связь", f"Факт '{target}' добавлен в заключения правила {rulename}.")
                        else:
                            messagebox.showinfo("Связь", f"Факт '{target}' уже там.")
                        break
                self.redraw(use_graphviz=False)
                return

            # остальные комбинации — показ сообщения
            messagebox.showinfo("Связь", "Поддерживается только: Факт -> Правило (добавить предпосылку) или Правило -> Факт (добавить заключение).")
            return

        # обычная отмена перетаскивания
        self.dragging = None

    def redraw_edges(self):
        # перерисовать всё (упрощенно): удаляем все линии и заново рисуем узлы+ребра
        # защита: если граф не определён, ничего не делаем
        if self.G is None:
            return

        self.canvas.delete("all")
        w = self.canvas.winfo_width() or 1000
        h = self.canvas.winfo_height() or 700
        node_sizes = {}

        for n, d in self.G.nodes(data=True):
            text = d.get("text", "")
            lines = text.split("\n")
            maxlen = max((len(l) for l in lines), default=1)
            pw = max(60, 7 * maxlen)
            ph = max(24, 14 * max(1, len(lines)))
            node_sizes[n] = (pw, ph)

        for n, d in self.G.nodes(data=True):
            nxn, nyn = self.pos.get(n, (0.5, 0.5))
            x = int(nxn * (w - 40) + 20)
            y = int((1 - nyn) * (h - 40) + 20)
            pw, ph = node_sizes[n]
            left, top, right, bottom = x - pw // 2, y - ph // 2, x + pw // 2, y + ph // 2
            if d.get("kind") == "rule":
                shape = self.canvas.create_rectangle(left, top, right, bottom, fill="white", outline="black", width=1)
            else:
                shape = self.canvas.create_oval(left, top, right, bottom, fill="white", outline="black", width=1)
            text_id = self.canvas.create_text(x, y, text=d.get("text", ""), font=("Arial", 10), width=pw - 8)
            self.node_items[n] = {"shape": shape, "text": text_id, "bbox": (left, top, right, bottom)}

        if hasattr(self.G, "edges"):
            for u, v in self.G.edges():
                if u in self.node_items and v in self.node_items:
                    ubox = self.node_items[u]["bbox"]
                    vbox = self.node_items[v]["bbox"]
                    x1 = (ubox[0] + ubox[2]) // 2
                    y1 = (ubox[1] + ubox[3]) // 2
                    x2 = (vbox[0] + vbox[2]) // 2
                    y2 = (vbox[1] + vbox[3]) // 2
                    line = self.canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, width=1)
                    self.canvas.tag_lower(line)

        # поднять узлы вверх
        for n in list(self.node_items.keys()):
            self.canvas.tag_raise(self.node_items[n]["shape"])
            self.canvas.tag_raise(self.node_items[n]["text"])

    # контекстное меню (русский)
    def on_right_click(self, event):
        node = self.find_node_at(event)
        menu = tk.Menu(self.root, tearoff=0)
        if node:
            if isinstance(node, str) and node.startswith("[") and node.endswith("]"):
                menu.add_command(label="Изменить правило", command=lambda n=node: self.edit_rule_from_node(n))
                menu.add_command(label="Удалить правило", command=lambda n=node: self.delete_rule_from_node(n))
            else:
                menu.add_command(label="Переименовать факт", command=lambda n=node: self.rename_fact(n))
                menu.add_command(label="Удалить факт", command=lambda n=node: self.delete_fact(n))
        else:
            menu.add_command(label="Добавить правило", command=self.add_rule_dialog)
            menu.add_command(label="Добавить факт", command=self.add_fact)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def edit_rule_from_node(self, node):
        if not node:
            return
        name = node.strip("[]")
        for i, r in enumerate(self.rules):
            if r.name == name:
                dlg = RuleDialog(self.root, init={"name": r.name, "ants": r.antecedents, "cons": r.consequents, "desc": r.description})
                if dlg.result:
                    self.rules[i] = Rule(dlg.result["name"], dlg.result["ants"], dlg.result["cons"], dlg.result["desc"])
                    self.redraw(use_graphviz=True)
                return

    def delete_rule_from_node(self, node):
        if not node:
            return
        name = node.strip("[]")
        for i, r in enumerate(self.rules):
            if r.name == name:
                if messagebox.askyesno("Удалить", f"Удалить правило {name}?"):
                    del self.rules[i]
                    self.redraw(use_graphviz=True)
                return

    def rename_fact(self, node):
        if not node:
            return
        new = simpledialog.askstring("Переименование", "Новое имя факта:", initialvalue=node)
        if not new:
            return
        for r in self.rules:
            r.antecedents = [new if a == node else a for a in r.antecedents]
            r.consequents = [new if c == node else c for c in r.consequents]
        self.redraw(use_graphviz=False)

    def delete_fact(self, node):
        if not node:
            return
        if not messagebox.askyesno("Удалить факт", f"Удалить факт {node}? Это удалит его из всех правил."):
            return
        for r in self.rules:
            r.antecedents = [a for a in r.antecedents if a != node]
            r.consequents = [c for c in r.consequents if c != node]
        self.redraw(use_graphviz=False)


class RuleDialog:
    def __init__(self, master, init=None):
        self.result = None
        self.d = tk.Toplevel(master)
        self.d.transient(master)
        self.d.grab_set()
        self.d.title("Правило")
        ttk.Label(self.d, text="Имя правила:").grid(row=0, column=0, sticky="w")
        self.name_e = ttk.Entry(self.d)
        self.name_e.grid(row=0, column=1)
        ttk.Label(self.d, text="Предшествующие события (через запятую):").grid(row=1, column=0, sticky="w")
        self.ants_e = ttk.Entry(self.d)
        self.ants_e.grid(row=1, column=1)
        ttk.Label(self.d, text="Последствия (через запятую):").grid(row=2, column=0, sticky="w")
        self.cons_e = ttk.Entry(self.d)
        self.cons_e.grid(row=2, column=1)
        ttk.Label(self.d, text="Описание:").grid(row=3, column=0, sticky="w")
        self.desc_e = ttk.Entry(self.d)
        self.desc_e.grid(row=3, column=1)
        if init:
            self.name_e.insert(0, init.get("name", ""))
            self.ants_e.insert(0, ",".join(init.get("ants", [])))
            self.cons_e.insert(0, ",".join(init.get("cons", [])))
            self.desc_e.insert(0, init.get("desc", ""))
        ttk.Button(self.d, text="OK", command=self.on_ok).grid(row=4, column=0)
        ttk.Button(self.d, text="Отмена", command=self.on_cancel).grid(row=4, column=1)
        master.wait_window(self.d)

    def on_ok(self):
        name = (self.name_e.get() or "").strip()
        ants = [s.strip() for s in (self.ants_e.get() or "").split(",") if s.strip()]
        cons = [s.strip() for s in (self.cons_e.get() or "").split(",") if s.strip()]
        desc = (self.desc_e.get() or "").strip()
        if not name or not ants or not cons:
            messagebox.showwarning("Валидация", "Имя, Предшествующие события и Последствия обязательны")
            return
        self.result = {"name": name, "ants": ants, "cons": cons, "desc": desc}
        self.d.destroy()

    def on_cancel(self):
        self.d.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    from tkinter import ttk  # ensure ttk loaded for dialogs
    app = App(root)
    root.mainloop()