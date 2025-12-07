import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import pandas as pd

class FuzzySetLab1:
    def __init__(self, root):
        self.root = root
        self.root.title("Lab1")
        self.root.geometry("1400x800")
        
        # Создаем вкладки
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True)
        
        # Вкладка 1: Основные операции
        self.tab1 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab1, text="Задание 1: Основные операции")
        self.setup_tab1()
        
        # Вкладка 2: Композиция отношений
        self.tab2 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab2, text="Задание 2: Композиция отношений")
        self.setup_tab2()
        
        # Вкладка 3: Отчет
        self.tab3 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab3, text="Отчет")
        self.setup_tab3()
    
    def setup_tab1(self):
        # Панель управления
        control_frame = ttk.LabelFrame(self.tab1, text="Параметры задания", padding=10)
        control_frame.pack(side=tk.LEFT, fill='y', padx=5, pady=5)
        
        # Параметры
        ttk.Label(control_frame, text="Понятие:").grid(row=0, column=0, sticky='w', pady=2)
        self.concept_var = tk.StringVar(value="Скорость автомобиля")
        ttk.Label(control_frame, textvariable=self.concept_var, font=('Arial', 10, 'bold')).grid(row=0, column=1, pady=2)
        
        ttk.Label(control_frame, text="Диапазон [0, xmax]:").grid(row=1, column=0, sticky='w', pady=2)
        self.xmax_var = tk.DoubleVar(value=100.0)
        ttk.Entry(control_frame, textvariable=self.xmax_var, width=10).grid(row=1, column=1, pady=2)
        
        ttk.Label(control_frame, text="Точка x0:").grid(row=2, column=0, sticky='w', pady=2)
        self.x0_var = tk.DoubleVar(value=30.0)
        ttk.Entry(control_frame, textvariable=self.x0_var, width=10).grid(row=2, column=1, pady=2)
        
        # Параметры функций принадлежности
        ttk.Label(control_frame, text="\nПараметры ФП:", font=('Arial', 10, 'bold')).grid(row=3, column=0, columnspan=2, pady=5)
        
        # Z-функция (A1)
        ttk.Label(control_frame, text="A1 (Z-функция):").grid(row=4, column=0, sticky='w', pady=2)
        self.z_params = tk.StringVar(value="a=20, b=40")
        ttk.Entry(control_frame, textvariable=self.z_params, width=15).grid(row=4, column=1, pady=2)
        
        # Трапециевидная (A2)
        ttk.Label(control_frame, text="A2 (трапеция):").grid(row=5, column=0, sticky='w', pady=2)
        self.trap_params = tk.StringVar(value="a=30, b=50, c=60, d=80")
        ttk.Entry(control_frame, textvariable=self.trap_params, width=15).grid(row=5, column=1, pady=2)
        
        # S-функция (A3)
        ttk.Label(control_frame, text="A3 (S-функция):").grid(row=6, column=0, sticky='w', pady=2)
        self.s_params = tk.StringVar(value="a=60, b=80")
        ttk.Entry(control_frame, textvariable=self.s_params, width=15).grid(row=6, column=1, pady=2)
        
        # Кнопки управления
        ttk.Button(control_frame, text="Построить графики", command=self.plot_fuzzy_sets).grid(row=7, column=0, columnspan=2, pady=10)
        ttk.Button(control_frame, text="Выполнить операции", command=self.perform_operations).grid(row=8, column=0, columnspan=2, pady=5)
        ttk.Button(control_frame, text="Показать свойства A2", command=self.show_a2_properties).grid(row=9, column=0, columnspan=2, pady=5)
        ttk.Button(control_frame, text="Лингв. модификация", command=self.linguistic_modification).grid(row=10, column=0, columnspan=2, pady=5)
        
        # Область для графиков
        self.graph_frame = ttk.Frame(self.tab1)
        self.graph_frame.pack(side=tk.RIGHT, fill='both', expand=True, padx=5, pady=5)
        
        self.figure = Figure(figsize=(10, 8))
        self.canvas = FigureCanvasTkAgg(self.figure, self.graph_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Текстовая область для результатов
        self.result_text = scrolledtext.ScrolledText(self.tab1, height=15, width=80)
        self.result_text.pack(side=tk.BOTTOM, fill='x', padx=5, pady=5)
    
    def setup_tab2(self):
        # Определяем отношения R1 и R2 из варианта 1
        self.R1 = np.array([
            [0.9, 0.8, 0.3, 0.5, 0.7],
            [0.9, 0.5, 0.9, 0.4, 0.8],
            [0.8, 0.9, 0.6, 0.5, 0.8],
            [0.4, 0.3, 0.5, 0.5, 0.2],
            [0.5, 0.1, 0.9, 0.2, 0.6],
            [0.3, 0.2, 0.8, 0.2, 0.2],
            [0.6, 0.2, 0.9, 0.3, 0.2],
            [0.2, 0.2, 0.8, 0.3, 0.3],
            [0.9, 0.5, 0.6, 0.9, 0.3],
            [0.8, 0.5, 0.3, 0.8, 0.2]
        ])
        
        self.R2 = np.array([
            [0.9, 0.8, 0.7, 0.9, 1.0],
            [0.6, 0.4, 0.8, 0.5, 0.6],
            [0.5, 0.2, 0.3, 0.8, 0.7],
            [0.5, 0.9, 0.5, 0.8, 0.4],
            [1.0, 0.6, 0.5, 0.7, 0.4],
            [0.4, 0.5, 1.0, 0.7, 0.8],
            [0.5, 0.8, 0.9, 0.5, 0.4],
            [0.5, 0.6, 0.7, 0.6, 0.5],
            [0.8, 1.0, 0.2, 0.5, 0.6],
            [0.3, 0.5, 0.9, 0.6, 0.8]
        ])
        
        # Панель управления
        control_frame = ttk.LabelFrame(self.tab2, text="Композиция нечетких отношений", padding=10)
        control_frame.pack(side=tk.LEFT, fill='y', padx=5, pady=5)
        
        ttk.Label(control_frame, text="Отношение R1 (10x5):", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        ttk.Label(control_frame, text="Психофизиологические\nхарактеристики → Специальности").grid(row=1, column=0, sticky='w', pady=2)
        
        ttk.Label(control_frame, text="\nОтношение R2 (10x5):", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', pady=5)
        ttk.Label(control_frame, text="Психофизиологические\nхарактеристики → Кандидаты").grid(row=3, column=0, sticky='w', pady=2)
        
        ttk.Button(control_frame, text="Max-Min композиция", command=self.max_min_composition).grid(row=4, column=0, pady=10)
        ttk.Button(control_frame, text="Max-Prod композиция", command=self.max_prod_composition).grid(row=5, column=0, pady=5)
        ttk.Button(control_frame, text="Сравнить результаты", command=self.compare_compositions).grid(row=6, column=0, pady=10)
        
        # Область для вывода результатов
        result_frame = ttk.Frame(self.tab2)
        result_frame.pack(side=tk.RIGHT, fill='both', expand=True, padx=5, pady=5)
        
        # Таблицы для результатов
        self.result_label = ttk.Label(result_frame, text="Результаты композиции", font=('Arial', 12, 'bold'))
        self.result_label.pack(pady=5)
        
        self.result_text2 = scrolledtext.ScrolledText(result_frame, height=20, width=80)
        self.result_text2.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Область для графика
        self.figure2 = Figure(figsize=(8, 6))
        self.canvas2 = FigureCanvasTkAgg(self.figure2, result_frame)
        self.canvas2.get_tk_widget().pack(fill='both', expand=True)
    
    def setup_tab3(self):
        # Текстовая область для отчета
        report_text = scrolledtext.ScrolledText(self.tab3, height=40, width=100)
        report_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Заголовок отчета
        report = "="*80 + "\n"
        report += "ОТЧЕТ ПО ПРАКТИЧЕСКОЙ РАБОТЕ №1\n"
        report += "НЕЧЕТКИЕ МНОЖЕСТВА\n"
        report += "="*80 + "\n\n"
        
        report += "1. ЦЕЛЬ РАБОТЫ:\n"
        report += "   Закрепление знаний о нечетких множествах, приобретение навыков проведения\n"
        report += "   нечетких операций и построения нечетких отношений.\n\n"
        
        report += "2. ВЫПОЛНЕННЫЕ ЗАДАНИЯ:\n"
        report += "   2.1. Задание 1: Операции с нечеткими множествами\n"
        report += "        - Построены три нечетких подмножества: A1 (Z-тип), A2 (трапециевидное), A3 (S-тип)\n"
        report += "        - Определены значения функций принадлежности в точке x0\n"
        report += "        - Выполнены операции: дополнение, пересечение, объединение\n"
        report += "        - Проведена лингвистическая модификация (концентрация и растяжение)\n\n"
        
        report += "   2.2. Задание 2: Композиция нечетких отношений\n"
        report += "        - Выполнена max-min композиция отношений R1 и R2\n"
        report += "        - Выполнена max-prod композиция отношений R1 и R2\n"
        report += "        - Проведен сравнительный анализ результатов\n\n"
        
        report += "3. ВЫВОДЫ:\n"
        report += "   - Освоены основные операции с нечеткими множествами\n"
        report += "   - Приобретены навыки работы с различными типами функций принадлежности\n"
        report += "   - Освоены методы композиции нечетких отношений\n"
        report += "   - Получены практические навыки применения теории нечетких множеств\n"
        
        report_text.insert('1.0', report)
        report_text.config(state='disabled')
    
    # ========== Функции для задания 1 ==========
    
    def z_function(self, x, a, b):
        """Z-образная функция принадлежности"""
        if x <= a:
            return 1.0
        elif a < x <= (a + b) / 2:
            return 1 - 2 * ((x - a) / (b - a)) ** 2
        elif (a + b) / 2 < x <= b:
            return 2 * ((b - x) / (b - a)) ** 2
        else:
            return 0.0
    
    def trapezoidal_function(self, x, a, b, c, d):
        """Трапециевидная функция принадлежности"""
        if x <= a:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return 1.0
        elif c < x <= d:
            return (d - x) / (d - c)
        else:
            return 0.0
    
    def s_function(self, x, a, b):
        """S-образная функция принадлежности"""
        if x <= a:
            return 0.0
        elif a < x <= (a + b) / 2:
            return 2 * ((x - a) / (b - a)) ** 2
        elif (a + b) / 2 < x <= b:
            return 1 - 2 * ((b - x) / (b - a)) ** 2
        else:
            return 1.0
    
    def plot_fuzzy_sets(self):
        """Построение графиков функций принадлежности"""
        x_max = self.xmax_var.get()
        x0 = self.x0_var.get()
        
        # Парсим параметры
        z_params_dict = self.parse_params(self.z_params.get())
        trap_params_dict = self.parse_params(self.trap_params.get())
        s_params_dict = self.parse_params(self.s_params.get())
        
        # Создаем массив x
        x = np.linspace(0, x_max, 500)
        
        # Вычисляем функции принадлежности
        mu_a1 = np.array([self.z_function(xi, z_params_dict['a'], z_params_dict['b']) for xi in x])
        mu_a2 = np.array([self.trapezoidal_function(xi, trap_params_dict['a'], trap_params_dict['b'], 
                                                    trap_params_dict['c'], trap_params_dict['d']) for xi in x])
        mu_a3 = np.array([self.s_function(xi, s_params_dict['a'], s_params_dict['b']) for xi in x])
        
        # Очищаем предыдущий график
        self.figure.clear()
        
        # Создаем subplots
        ax1 = self.figure.add_subplot(221)
        ax2 = self.figure.add_subplot(222)
        ax3 = self.figure.add_subplot(223)
        ax4 = self.figure.add_subplot(224)
        
        # График 1: Все три функции
        ax1.plot(x, mu_a1, 'b-', linewidth=2, label='A1 (Z-тип)')
        ax1.plot(x, mu_a2, 'r-', linewidth=2, label='A2 (трапеция)')
        ax1.plot(x, mu_a3, 'g-', linewidth=2, label='A3 (S-тип)')
        ax1.axvline(x=x0, color='k', linestyle='--', alpha=0.5, label=f'x0={x0}')
        ax1.set_xlabel('x')
        ax1.set_ylabel('μ(x)')
        ax1.set_title('Функции принадлежности')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # График 2: Z-функция
        ax2.plot(x, mu_a1, 'b-', linewidth=2)
        ax2.fill_between(x, 0, mu_a1, alpha=0.3)
        ax2.set_xlabel('x')
        ax2.set_ylabel('μ(x)')
        ax2.set_title('A1: Z-образная функция')
        ax2.grid(True, alpha=0.3)
        
        # График 3: Трапециевидная функция
        ax3.plot(x, mu_a2, 'r-', linewidth=2)
        ax3.fill_between(x, 0, mu_a2, alpha=0.3)
        ax3.set_xlabel('x')
        ax3.set_ylabel('μ(x)')
        ax3.set_title('A2: Трапециевидная функция')
        ax3.grid(True, alpha=0.3)
        
        # График 4: S-функция
        ax4.plot(x, mu_a3, 'g-', linewidth=2)
        ax4.fill_between(x, 0, mu_a3, alpha=0.3)
        ax4.set_xlabel('x')
        ax4.set_ylabel('μ(x)')
        ax4.set_title('A3: S-образная функция')
        ax4.grid(True, alpha=0.3)
        
        self.figure.tight_layout()
        self.canvas.draw()
        
        # Выводим значения в точке x0
        mu_a1_x0 = self.z_function(x0, z_params_dict['a'], z_params_dict['b'])
        mu_a2_x0 = self.trapezoidal_function(x0, trap_params_dict['a'], trap_params_dict['b'], 
                                             trap_params_dict['c'], trap_params_dict['d'])
        mu_a3_x0 = self.s_function(x0, s_params_dict['a'], s_params_dict['b'])
        
        result = f"Значения в точке x0 = {x0}:\n"
        result += f"  μ_A1(x0) = {mu_a1_x0:.3f}\n"
        result += f"  μ_A2(x0) = {mu_a2_x0:.3f}\n"
        result += f"  μ_A3(x0) = {mu_a3_x0:.3f}\n"
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', result)
        
        # Сохраняем данные для использования в других функциях
        self.x = x
        self.mu_a1 = mu_a1
        self.mu_a2 = mu_a2
        self.mu_a3 = mu_a3
        self.z_params_dict = z_params_dict
        self.trap_params_dict = trap_params_dict
        self.s_params_dict = s_params_dict
    
    def parse_params(self, param_str):
        """Парсинг строки параметров"""
        params = {}
        for item in param_str.split(','):
            key, value = item.strip().split('=')
            params[key.strip()] = float(value.strip())
        return params
    
    def perform_operations(self):
        """Выполнение операций с нечеткими множествами"""
        if not hasattr(self, 'mu_a1'):
            messagebox.showwarning("Предупреждение", "Сначала постройте графики!")
            return
        
        x0 = self.x0_var.get()
        
        # Операция дополнения A1
        complement_a1 = 1 - self.mu_a1
        
        # Операции пересечения (T-нормы)
        t_min = np.minimum(self.mu_a1, self.mu_a2)  # MIN
        t_prod = self.mu_a1 * self.mu_a2  # PROD
        t_max = np.maximum(0, self.mu_a1 + self.mu_a2 - 1)  # Ограниченная разность
        
        # Операции объединения (S-нормы)
        s_max = np.maximum(self.mu_a1, self.mu_a2)  # MAX
        s_sum = self.mu_a1 + self.mu_a2 - self.mu_a1 * self.mu_a2  # Алгебраическая сумма
        s_min = np.minimum(1, self.mu_a1 + self.mu_a2)  # Ограниченная сумма
        
        # Строим графики операций
        self.figure.clear()
        
        # Создаем subplots
        ax1 = self.figure.add_subplot(231)
        ax2 = self.figure.add_subplot(232)
        ax3 = self.figure.add_subplot(233)
        ax4 = self.figure.add_subplot(234)
        ax5 = self.figure.add_subplot(235)
        ax6 = self.figure.add_subplot(236)
        
        # График 1: Дополнение A1
        ax1.plot(self.x, self.mu_a1, 'b-', alpha=0.5, label='A1')
        ax1.plot(self.x, complement_a1, 'r-', label='¬A1')
        ax1.set_xlabel('x')
        ax1.set_ylabel('μ(x)')
        ax1.set_title('Дополнение A1')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # График 2: Пересечение MIN
        ax2.plot(self.x, t_min, 'g-')
        ax2.fill_between(self.x, 0, t_min, alpha=0.3)
        ax2.set_xlabel('x')
        ax2.set_ylabel('μ(x)')
        ax2.set_title('A1∩A2 (MIN)')
        ax2.grid(True, alpha=0.3)
        
        # График 3: Пересечение PROD
        ax3.plot(self.x, t_prod, 'g-')
        ax3.fill_between(self.x, 0, t_prod, alpha=0.3)
        ax3.set_xlabel('x')
        ax3.set_ylabel('μ(x)')
        ax3.set_title('A1∩A2 (PROD)')
        ax3.grid(True, alpha=0.3)
        
        # График 4: Пересечение ограниченная разность
        ax4.plot(self.x, t_max, 'g-')
        ax4.fill_between(self.x, 0, t_max, alpha=0.3)
        ax4.set_xlabel('x')
        ax4.set_ylabel('μ(x)')
        ax4.set_title('A1∩A2 (ограниченная)')
        ax4.grid(True, alpha=0.3)
        
        # График 5: Объединение MAX
        ax5.plot(self.x, s_max, 'm-')
        ax5.fill_between(self.x, 0, s_max, alpha=0.3)
        ax5.set_xlabel('x')
        ax5.set_ylabel('μ(x)')
        ax5.set_title('A1∪A2 (MAX)')
        ax5.grid(True, alpha=0.3)
        
        # График 6: Объединение алгебраическая сумма
        ax6.plot(self.x, s_sum, 'm-')
        ax6.fill_between(self.x, 0, s_sum, alpha=0.3)
        ax6.set_xlabel('x')
        ax6.set_ylabel('μ(x)')
        ax6.set_title('A1∪A2 (алгебраическая)')
        ax6.grid(True, alpha=0.3)
        
        self.figure.tight_layout()
        self.canvas.draw()
        
        # Выводим результаты операций в точке x0
        idx = np.abs(self.x - x0).argmin()
        
        result = "РЕЗУЛЬТАТЫ ОПЕРАЦИЙ:\n\n"
        result += f"В точке x0 = {x0}:\n"
        result += f"  μ_A1(x0) = {self.mu_a1[idx]:.3f}\n"
        result += f"  μ_A2(x0) = {self.mu_a2[idx]:.3f}\n"
        result += f"  μ_¬A1(x0) = {complement_a1[idx]:.3f}\n\n"
        
        result += "Пересечение (A1∩A2):\n"
        result += f"  T_min = {t_min[idx]:.3f}\n"
        result += f"  T_prod = {t_prod[idx]:.3f}\n"
        result += f"  T_max = {t_max[idx]:.3f}\n\n"
        
        result += "Объединение (A1∪A2):\n"
        result += f"  S_max = {s_max[idx]:.3f}\n"
        result += f"  S_sum = {s_sum[idx]:.3f}\n"
        result += f"  S_min = {s_min[idx]:.3f}\n"
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', result)
    
    def show_a2_properties(self):
        """Показать свойства нечеткого множества A2"""
        if not hasattr(self, 'mu_a2'):
            messagebox.showwarning("Предупреждение", "Сначала постройте графики!")
            return
        
        # Носитель (значения > 0)
        support_indices = np.where(self.mu_a2 > 0)[0]
        if len(support_indices) > 0:
            support_min = self.x[support_indices[0]]
            support_max = self.x[support_indices[-1]]
            support = f"[{support_min:.1f}, {support_max:.1f}]"
        else:
            support = "∅"
        
        # Ядро (значения = 1)
        core_indices = np.where(self.mu_a2 == 1)[0]
        if len(core_indices) > 0:
            core_min = self.x[core_indices[0]]
            core_max = self.x[core_indices[-1]]
            core = f"[{core_min:.1f}, {core_max:.1f}]"
        else:
            core = "∅"
        
        # Точка перехода (значение = 0.5)
        # Находим точку, где функция пересекает 0.5 при возрастании
        for i in range(1, len(self.mu_a2)):
            if self.mu_a2[i-1] < 0.5 and self.mu_a2[i] >= 0.5:
                transition = self.x[i]
                break
        else:
            transition = "не определена"
        
        # Высота
        height = np.max(self.mu_a2)
        
        result = "СВОЙСТВА НЕЧЕТКОГО МНОЖЕСТВА A2:\n\n"
        result += f"1. Носитель: {support}\n"
        result += f"2. Ядро: {core}\n"
        result += f"3. Точка перехода (μ=0.5): {transition}\n"
        result += f"4. Высота: {height:.3f}\n"
        result += f"5. Нормальность: {'нормальное' if height == 1 else 'субнормальное'}\n"
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', result)
    
    def linguistic_modification(self):
        """Лингвистическая модификация A2"""
        if not hasattr(self, 'mu_a2'):
            messagebox.showwarning("Предупреждение", "Сначала постройте графики!")
            return
        
        # Концентрация ("очень") - квадрат функции
        concentration = self.mu_a2 ** 2
        
        # Растяжение ("довольно") - квадратный корень
        dilation = np.sqrt(self.mu_a2)
        
        # Строим графики
        self.figure.clear()
        
        ax1 = self.figure.add_subplot(131)
        ax2 = self.figure.add_subplot(132)
        ax3 = self.figure.add_subplot(133)
        
        # Исходная функция
        ax1.plot(self.x, self.mu_a2, 'b-', linewidth=2)
        ax1.fill_between(self.x, 0, self.mu_a2, alpha=0.3)
        ax1.set_xlabel('x')
        ax1.set_ylabel('μ(x)')
        ax1.set_title('Исходное A2: "холодный"')
        ax1.grid(True, alpha=0.3)
        
        # Концентрация
        ax2.plot(self.x, concentration, 'r-', linewidth=2)
        ax2.fill_between(self.x, 0, concentration, alpha=0.3)
        ax2.set_xlabel('x')
        ax2.set_ylabel('μ(x)')
        ax2.set_title('Концентрация: "очень холодный"')
        ax2.grid(True, alpha=0.3)
        
        # Растяжение
        ax3.plot(self.x, dilation, 'g-', linewidth=2)
        ax3.fill_between(self.x, 0, dilation, alpha=0.3)
        ax3.set_xlabel('x')
        ax3.set_ylabel('μ(x)')
        ax3.set_title('Растяжение: "довольно холодный"')
        ax3.grid(True, alpha=0.3)
        
        self.figure.tight_layout()
        self.canvas.draw()
        
        # Выводим результаты
        result = "ЛИНГВИСТИЧЕСКАЯ МОДИФИКАЦИЯ A2:\n\n"
        result += "Операторы:\n"
        result += "1. Концентрация (CON): μ_CON(A)(x) = [μ_A(x)]²\n"
        result += "   Значение: 'очень холодный'\n\n"
        result += "2. Растяжение (DIL): μ_DIL(A)(x) = √μ_A(x)\n"
        result += "   Значение: 'довольно холодный'\n\n"
        result += "Результат: Получены производные нечеткие множества\n"
        result += "на основе исходного множества A2."
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', result)
    
    # ========== Функции для задания 2 ==========
    
    def max_min_composition(self):
        """Max-Min композиция отношений R1 и R2"""
        # R1: 10x5, R2: 10x5 → результат: 5x5
        result = np.zeros((5, 5))
        
        for i in range(5):  # Специальности
            for j in range(5):  # Кандидаты
                max_val = 0
                for k in range(10):  # Психофизиологические характеристики
                    min_val = min(self.R1[k, i], self.R2[k, j])
                    max_val = max(max_val, min_val)
                result[i, j] = max_val
        
        self.display_composition_result(result, "Max-Min композиция")
    
    def max_prod_composition(self):
        """Max-Prod композиция отношений R1 и R2"""
        result = np.zeros((5, 5))
        
        for i in range(5):  # Специальности
            for j in range(5):  # Кандидаты
                max_val = 0
                for k in range(10):  # Психофизиологические характеристики
                    prod_val = self.R1[k, i] * self.R2[k, j]
                    max_val = max(max_val, prod_val)
                result[i, j] = max_val
        
        self.display_composition_result(result, "Max-Prod композиция")
    
    def display_composition_result(self, result, title):
        """Отображение результатов композиции"""
        # Специальности
        specialties = ["Менеджер", "Программист", "Водитель", "Секретарь", "Переводчик"]
        candidates = ["Петров", "Иванов", "Сидоров", "Васильева", "Григорьева"]
        
        # Формируем текст результата
        result_text = f"{title}\n"
        result_text += "=" * 50 + "\n\n"
        result_text += "Соответствие специальностей и кандидатов:\n\n"
        
        # Таблица
        result_text += "          " + "".join([f"{cand:12}" for cand in candidates]) + "\n"
        for i, spec in enumerate(specialties):
            result_text += f"{spec:10}"
            for j in range(5):
                result_text += f"{result[i, j]:12.3f}"
            result_text += "\n"
        
        # Находим лучшие соответствия
        result_text += "\nНАИЛУЧШИЕ СООТВЕТСТВИЯ:\n"
        for i, spec in enumerate(specialties):
            max_idx = np.argmax(result[i, :])
            result_text += f"{spec}: {candidates[max_idx]} (μ={result[i, max_idx]:.3f})\n"
        
        self.result_text2.delete('1.0', tk.END)
        self.result_text2.insert('1.0', result_text)
        
        # Строим тепловую карту
        self.figure2.clear()
        ax = self.figure2.add_subplot(111)
        
        im = ax.imshow(result, cmap='YlOrRd', vmin=0, vmax=1)
        
        # Добавляем подписи
        ax.set_xticks(range(len(candidates)))
        ax.set_yticks(range(len(specialties)))
        ax.set_xticklabels(candidates, rotation=45)
        ax.set_yticklabels(specialties)
        
        # Добавляем значения в ячейки
        for i in range(len(specialties)):
            for j in range(len(candidates)):
                text = ax.text(j, i, f'{result[i, j]:.2f}',
                              ha="center", va="center", color="black")
        
        ax.set_title(title)
        self.figure2.tight_layout()
        self.canvas2.draw()
        
        # Сохраняем результат для сравнения
        if title == "Max-Min композиция":
            self.max_min_result = result
        else:
            self.max_prod_result = result
    
    def compare_compositions(self):
        """Сравнение результатов двух композиций"""
        if not hasattr(self, 'max_min_result') or not hasattr(self, 'max_prod_result'):
            messagebox.showwarning("Предупреждение", "Сначала выполните обе композиции!")
            return
        
        # Вычисляем разницу
        difference = self.max_min_result - self.max_prod_result
        
        # Формируем текст сравнения
        result_text = "СРАВНИТЕЛЬНЫЙ АНАЛИЗ КОМПОЗИЦИЙ\n"
        result_text += "=" * 50 + "\n\n"
        
        result_text += "Разница (Max-Min - Max-Prod):\n"
        result_text += "(положительные значения - Max-Min дает более высокие оценки)\n\n"
        
        specialties = ["Менеджер", "Программист", "Водитель", "Секретарь", "Переводчик"]
        candidates = ["Петров", "Иванов", "Сидоров", "Васильева", "Григорьева"]
        
        # Таблица разницы
        result_text += "          " + "".join([f"{cand:12}" for cand in candidates]) + "\n"
        for i, spec in enumerate(specialties):
            result_text += f"{spec:10}"
            for j in range(5):
                result_text += f"{difference[i, j]:12.3f}"
            result_text += "\n"
        
        # Статистика
        result_text += f"\nСРЕДНЯЯ РАЗНИЦА: {np.mean(difference):.4f}\n"
        result_text += f"МАКСИМАЛЬНАЯ РАЗНИЦА: {np.max(difference):.4f}\n"
        result_text += f"МИНИМАЛЬНАЯ РАЗНИЦА: {np.min(difference):.4f}\n\n"
        
        # Выводы
        result_text += "ВЫВОДЫ:\n"
        result_text += "1. Max-Min композиция обычно дает более высокие значения,\n"
        result_text += "   так как оператор MIN менее строгий\n"
        result_text += "2. Max-Prod композиция более чувствительна к малым значениям\n"
        result_text += "3. Для данной задачи оптимальные кандидаты одинаковы\n"
        result_text += "   при использовании обоих методов\n"
        
        self.result_text2.delete('1.0', tk.END)
        self.result_text2.insert('1.0', result_text)
        
        # Строим график сравнения
        self.figure2.clear()
        
        ax1 = self.figure2.add_subplot(121)
        ax2 = self.figure2.add_subplot(122)
        
        # Гистограмма средних значений по специальностям
        avg_min = np.mean(self.max_min_result, axis=1)
        avg_prod = np.mean(self.max_prod_result, axis=1)
        
        x = np.arange(len(specialties))
        width = 0.35
        
        ax1.bar(x - width/2, avg_min, width, label='Max-Min', alpha=0.8)
        ax1.bar(x + width/2, avg_prod, width, label='Max-Prod', alpha=0.8)
        ax1.set_xlabel('Специальности')
        ax1.set_ylabel('Среднее значение μ')
        ax1.set_title('Сравнение средних значений')
        ax1.set_xticks(x)
        ax1.set_xticklabels(specialties, rotation=45)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Тепловая карта разницы
        im = ax2.imshow(difference, cmap='RdBu', vmin=-0.5, vmax=0.5)
        ax2.set_xticks(range(len(candidates)))
        ax2.set_yticks(range(len(specialties)))
        ax2.set_xticklabels(candidates, rotation=45)
        ax2.set_yticklabels(specialties)
        ax2.set_title('Разница между методами')
        
        # Цветовая шкала
        plt.colorbar(im, ax=ax2)
        
        self.figure2.tight_layout()
        self.canvas2.draw()

# ============================================
# ЛАБОРАТОРНАЯ РАБОТА №2: АЛГОРИТМЫ НЕЧЕТКОГО ЛОГИЧЕСКОГО ВЫВОДА
# ============================================

class FuzzyLogicLab2:
    def __init__(self, root):
        self.root = root
        self.root.title("Практическая работа №2: Алгоритмы нечеткого логического вывода")
        self.root.geometry("1400x800")
        
        # Создаем вкладки
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True)
        
        # Вкладка 1: Управление кондиционером
        self.tab1 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab1, text="Задание 1: Управление кондиционером")
        self.setup_tab1()
        
        # Вкладка 2: Алгоритм Такаги-Сугено
        self.tab2 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab2, text="Задание 2: Такаги-Сугено")
        self.setup_tab2()
        
        # Вкладка 3: Отчет
        self.tab3 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab3, text="Отчет")
        self.setup_tab3()
        
        # Инициализация функций принадлежности
        self.init_membership_functions()
    
    def setup_tab1(self):
        # Панель управления
        control_frame = ttk.LabelFrame(self.tab1, text="Параметры входа", padding=10)
        control_frame.pack(side=tk.LEFT, fill='y', padx=5, pady=5)
        
        # Входные значения (вариант 1)
        ttk.Label(control_frame, text="Температура воздуха x1*:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        self.x1_var = tk.DoubleVar(value=6.0)
        ttk.Entry(control_frame, textvariable=self.x1_var, width=10).grid(row=0, column=1, pady=5)
        ttk.Label(control_frame, text="°C").grid(row=0, column=2, padx=5)
        
        ttk.Label(control_frame, text="Скорость изменения x2*:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        self.x2_var = tk.DoubleVar(value=0.5)
        ttk.Entry(control_frame, textvariable=self.x2_var, width=10).grid(row=1, column=1, pady=5)
        ttk.Label(control_frame, text="°C/мин").grid(row=1, column=2, padx=5)
        
        # Методы дефаззификации
        ttk.Label(control_frame, text="\nМетод дефаззификации:", font=('Arial', 10, 'bold')).grid(row=2, column=0, columnspan=3, pady=5)
        
        self.defuzz_method = tk.StringVar(value="COG")
        methods = [("Центр тяжести (COG)", "COG"), 
                   ("Первый максимум (SOM)", "SOM"),
                   ("Последний максимум (LOM)", "LOM"),
                   ("Центр максимумов (MOM)", "MOM")]
        
        for i, (text, value) in enumerate(methods):
            ttk.Radiobutton(control_frame, text=text, variable=self.defuzz_method, 
                           value=value).grid(row=3+i, column=0, columnspan=3, sticky='w', pady=2)
        
        # Кнопки управления
        ttk.Button(control_frame, text="Алгоритм Мамдани", command=self.mamdani_algorithm).grid(row=7, column=0, columnspan=3, pady=10)
        ttk.Button(control_frame, text="Алгоритм Ларсена", command=self.larsen_algorithm).grid(row=8, column=0, columnspan=3, pady=5)
        ttk.Button(control_frame, text="Сравнить алгоритмы", command=self.compare_algorithms).grid(row=9, column=0, columnspan=3, pady=10)
        ttk.Button(control_frame, text="Показать базу правил", command=self.show_rule_base).grid(row=10, column=0, columnspan=3, pady=5)
        
        # Область для графиков
        self.graph_frame = ttk.Frame(self.tab1)
        self.graph_frame.pack(side=tk.RIGHT, fill='both', expand=True, padx=5, pady=5)
        
        self.figure = Figure(figsize=(10, 8))
        self.canvas = FigureCanvasTkAgg(self.figure, self.graph_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Текстовая область для результатов
        self.result_text = scrolledtext.ScrolledText(self.tab1, height=15, width=80)
        self.result_text.pack(side=tk.BOTTOM, fill='x', padx=5, pady=5)
    
    def setup_tab2(self):
        # Панель управления
        control_frame = ttk.LabelFrame(self.tab2, text="Параметры входа", padding=10)
        control_frame.pack(side=tk.LEFT, fill='y', padx=5, pady=5)
        
        # Входные значения (вариант 1)
        ttk.Label(control_frame, text="Вход x*:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        self.x_var = tk.DoubleVar(value=3.0)
        ttk.Entry(control_frame, textvariable=self.x_var, width=10).grid(row=0, column=1, pady=5)
        
        ttk.Label(control_frame, text="Вход y*:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        self.y_var = tk.DoubleVar(value=4.2)
        ttk.Entry(control_frame, textvariable=self.y_var, width=10).grid(row=1, column=1, pady=5)
        
        # Описание правил
        ttk.Label(control_frame, text="\nБаза правил:", font=('Arial', 10, 'bold')).grid(row=2, column=0, columnspan=2, pady=5)
        
        rules_text = """
        Правило 1:
        ЕСЛИ x1 = среднее И x2 = среднее
        ТО y = 2 + x1 + 2x2
        
        Правило 2:
        ЕСЛИ x1 = малое И x2 = высокое
        ТО y = 2 + 2x1 + 3x2
        """
        
        ttk.Label(control_frame, text=rules_text, justify=tk.LEFT).grid(row=3, column=0, columnspan=2, pady=5)
        
        # Кнопки управления
        ttk.Button(control_frame, text="Выполнить вывод", command=self.sugeno_algorithm).grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(control_frame, text="Построить графики", command=self.plot_sugeno).grid(row=5, column=0, columnspan=2, pady=5)
        
        # Область для графиков и результатов
        result_frame = ttk.Frame(self.tab2)
        result_frame.pack(side=tk.RIGHT, fill='both', expand=True, padx=5, pady=5)
        
        # Текстовая область
        self.result_text2 = scrolledtext.ScrolledText(result_frame, height=10, width=80)
        self.result_text2.pack(side=tk.TOP, fill='x', padx=5, pady=5)
        
        # Область для графиков
        self.figure2 = Figure(figsize=(8, 6))
        self.canvas2 = FigureCanvasTkAgg(self.figure2, result_frame)
        self.canvas2.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
    
    def setup_tab3(self):
        # Текстовая область для отчета
        report_text = scrolledtext.ScrolledText(self.tab3, height=40, width=100)
        report_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Заголовок отчета
        report = "="*80 + "\n"
        report += "ОТЧЕТ ПО ПРАКТИЧЕСКОЙ РАБОТЕ №2\n"
        report += "АЛГОРИТМЫ НЕЧЕТКОГО ЛОГИЧЕСКОГО ВЫВОДА\n"
        report += "="*80 + "\n\n"
        
        report += "1. ЦЕЛЬ РАБОТЫ:\n"
        report += "   Закрепление знаний о структуре системы нечеткого управления,\n"
        report += "   приобретение навыков применения алгоритмов нечеткого логического вывода.\n\n"
        
        report += "2. ВЫПОЛНЕННЫЕ ЗАДАНИЯ:\n"
        report += "   2.1. Задание 1: Система нечеткого управления кондиционером\n"
        report += "        - Реализованы алгоритмы Мамдани и Ларсена\n"
        report += "        - Использованы сложные правила типа MISO\n"
        report += "        - Применены различные методы дефаззификации\n"
        report += "        - Проведен сравнительный анализ алгоритмов\n\n"
        
        report += "   2.2. Задание 2: Алгоритм Такаги-Сугено\n"
        report += "        - Реализован алгоритм нечеткого вывода\n"
        report += "        - Использованы линейные функции в заключениях правил\n"
        report += "        - Получено четкое выходное значение\n\n"
        
        report += "3. ВЫВОДЫ:\n"
        report += "   - Освоены алгоритмы нечеткого логического вывода\n"
        report += "   - Приобретены навыки построения систем нечеткого управления\n"
        report += "   - Изучены различия между алгоритмами Мамдани, Ларсена и Такаги-Сугено\n"
        report += "   - Получен опыт применения нечеткой логики к практическим задачам\n"
        
        report_text.insert('1.0', report)
        report_text.config(state='disabled')
    
    def init_membership_functions(self):
        """Инициализация функций принадлежности для управления кондиционером"""
        # Функции принадлежности для температуры воздуха (x1)
        # Формат: (a, b, c) где a - левая граница, b - центр (максимум), c - правая граница
        self.x1_params = {
            'NB': (0, 5, 15),     # Очень холодная
            'NS': (10, 15, 20),   # Холодная
            'Z': (15, 20, 25),    # Нормальная
            'PS': (20, 25, 30),   # Теплая
            'PB': (25, 30, 35)    # Очень теплая
        }
        
        # Функции принадлежности для скорости изменения (x2)
        self.x2_params = {
            'NS': (-1.0, -0.5, 0.0),   # Отрицательная
            'Z': (-0.5, 0.0, 0.5),     # Нулевая
            'PS': (0.0, 0.5, 1.0)      # Положительная
        }
        
        # Функции принадлежности для выхода (угол поворота)
        self.y_params = {
            'NB': (-90, -90, -60),    # Очень большой влево
            'NM': (-90, -60, -30),    # Большой влево
            'NS': (-60, -30, 0),      # Небольшой влево
            'Z': (-30, 0, 30),        # Нуль
            'PS': (0, 30, 60),        # Небольшой вправо
            'PM': (30, 60, 90),       # Большой вправо
            'PB': (60, 90, 90)        # Очень большой вправо
        }
        
        # База правил (матричная форма) - 15 правил
        self.rule_matrix = {
            ('PB', 'PS'): 'NB',  # Правило 1: Если очень теплая И положительная -> очень большой влево
            ('PB', 'NS'): 'NS',  # Правило 2: Если очень теплая И отрицательная -> небольшой влево
            ('PS', 'PS'): 'NM',  # Правило 3: Если теплая И положительная -> большой влево
            ('PS', 'NS'): 'Z',   # Правило 4: Если теплая И отрицательная -> выключить
            ('NB', 'NS'): 'PB',  # Правило 5: Если очень холодная И отрицательная -> очень большой вправо
            ('NB', 'PS'): 'PS',  # Правило 6: Если очень холодная И положительная -> небольшой вправо
            ('NS', 'NS'): 'PM',  # Правило 7: Если холодная И отрицательная -> большой вправо
            ('NS', 'PS'): 'Z',   # Правило 8: Если холодная И положительная -> выключить
            ('PB', 'Z'): 'NM',   # Правило 9: Если очень теплая И нулевая -> большой влево
            ('PS', 'Z'): 'NS',   # Правило 10: Если теплая И нулевая -> небольшой влево
            ('NB', 'Z'): 'PM',   # Правило 11: Если очень холодная И нулевая -> большой вправо
            ('NS', 'Z'): 'PS',   # Правило 12: Если холодная И нулевая -> небольшой вправо
            ('Z', 'PS'): 'NS',   # Правило 13: Если нормальная И положительная -> небольшой влево
            ('Z', 'NS'): 'PS',   # Правило 14: Если нормальная И отрицательная -> небольшой вправо
            ('Z', 'Z'): 'Z'      # Правило 15: Если нормальная И нулевая -> выключить
        }
    
    def triangular_mf(self, x, a, b, c):
        """Треугольная функция принадлежности"""
        if x <= a:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return (c - x) / (c - b)
        else:
            return 0.0
    
    def get_membership(self, x, term, var_type='x1'):
        """Получить значение функции принадлежности"""
        if var_type == 'x1':
            params = self.x1_params.get(term, (0, 0, 0))
        elif var_type == 'x2':
            params = self.x2_params.get(term, (0, 0, 0))
        else:  # y
            params = self.y_params.get(term, (0, 0, 0))
        
        return self.triangular_mf(x, *params)
    
    def mamdani_algorithm(self):
        """Алгоритм Мамдани для управления кондиционером"""
        x1 = self.x1_var.get()
        x2 = self.x2_var.get()
        
        # 1. Фаззификация
        active_rules = []
        for (term1, term2), output_term in self.rule_matrix.items():
            mu1 = self.get_membership(x1, term1, 'x1')
            mu2 = self.get_membership(x2, term2, 'x2')
            
            if mu1 > 0 or mu2 > 0:
                # 2. Агрегирование (MIN)
                alpha = min(mu1, mu2)
                active_rules.append((alpha, output_term, term1, term2))
        
        if not active_rules:
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', "Нет активных правил для данных входов!")
            return
        
        # 3. Активизация и 4. Аккумуляция
        y_vals = np.linspace(-90, 90, 500)
        aggregated = np.zeros_like(y_vals)
        
        for alpha, output_term, term1, term2 in active_rules:
            # Вычисляем ФП вывода
            mu_output = np.array([self.get_membership(y, output_term, 'y') for y in y_vals])
            # Активизация (MIN)
            activated = np.minimum(alpha, mu_output)
            # Аккумуляция (MAX)
            aggregated = np.maximum(aggregated, activated)
        
        # 5. Дефаззификация
        y_result = self.defuzzify(y_vals, aggregated)
        
        # Отображение результатов
        self.display_results(x1, x2, active_rules, y_vals, aggregated, y_result, "Мамдани")
    
    def larsen_algorithm(self):
        """Алгоритм Ларсена для управления кондиционером"""
        x1 = self.x1_var.get()
        x2 = self.x2_var.get()
        
        # 1. Фаззификация
        active_rules = []
        for (term1, term2), output_term in self.rule_matrix.items():
            mu1 = self.get_membership(x1, term1, 'x1')
            mu2 = self.get_membership(x2, term2, 'x2')
            
            if mu1 > 0 or mu2 > 0:
                # 2. Агрегирование (MIN)
                alpha = min(mu1, mu2)
                active_rules.append((alpha, output_term, term1, term2))
        
        if not active_rules:
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', "Нет активных правил для данных входов!")
            return
        
        # 3. Активизация и 4. Аккумуляция
        y_vals = np.linspace(-90, 90, 500)
        aggregated = np.zeros_like(y_vals)
        
        for alpha, output_term, term1, term2 in active_rules:
            # Вычисляем ФП вывода
            mu_output = np.array([self.get_membership(y, output_term, 'y') for y in y_vals])
            # Активизация (PROD)
            activated = alpha * mu_output
            # Аккумуляция (MAX)
            aggregated = np.maximum(aggregated, activated)
        
        # 5. Дефаззификация
        y_result = self.defuzzify(y_vals, aggregated)
        
        # Отображение результатов
        self.display_results(x1, x2, active_rules, y_vals, aggregated, y_result, "Ларсена")
    
    def defuzzify(self, x, mu):
        """Дефаззификация различными методами"""
        method = self.defuzz_method.get()
        
        if np.sum(mu) == 0:
            return 0
        
        if method == "COG":  # Центр тяжести
            return np.sum(x * mu) / np.sum(mu)
        
        elif method == "SOM":  # Первый максимум
            max_val = np.max(mu)
            max_indices = np.where(mu == max_val)[0]
            return x[max_indices[0]]
        
        elif method == "LOM":  # Последний максимум
            max_val = np.max(mu)
            max_indices = np.where(mu == max_val)[0]
            return x[max_indices[-1]]
        
        elif method == "MOM":  # Центр максимумов
            max_val = np.max(mu)
            max_indices = np.where(mu == max_val)[0]
            return np.mean(x[max_indices])
        
        return 0
    
    def display_results(self, x1, x2, active_rules, y_vals, aggregated, y_result, algorithm):
        """Отображение результатов работы алгоритма"""
        # Формируем текст результата
        result_text = f"АЛГОРИТМ {algorithm.upper()}\n"
        result_text += "="*50 + "\n\n"
        
        result_text += f"Входные значения:\n"
        result_text += f"  x1* (температура) = {x1} °C\n"
        result_text += f"  x2* (скорость изменения) = {x2} °C/мин\n\n"
        
        result_text += f"Активные правила ({len(active_rules)}):\n"
        for i, (alpha, output_term, term1, term2) in enumerate(active_rules, 1):
            result_text += f"  Правило {i}: ЕСЛИ x1={term1}(μ={self.get_membership(x1, term1, 'x1'):.3f}) И "
            result_text += f"x2={term2}(μ={self.get_membership(x2, term2, 'x2'):.3f}) "
            result_text += f"ТО y={output_term}, α={alpha:.3f}\n"
        
        result_text += f"\nМетод дефаззификации: {self.defuzz_method.get()}\n"
        result_text += f"Результат: y* = {y_result:.2f}°\n\n"
        
        # Интерпретация результата
        if y_result < -60:
            action = "Включить режим 'холод' на полную мощность (очень большой угол влево)"
        elif y_result < -30:
            action = "Включить режим 'холод' на среднюю мощность (большой угол влево)"
        elif y_result < 0:
            action = "Включить режим 'холод' на малую мощность (небольшой угол влево)"
        elif y_result == 0:
            action = "Выключить кондиционер"
        elif y_result <= 30:
            action = "Включить режим 'тепло' на малую мощность (небольшой угол вправо)"
        elif y_result <= 60:
            action = "Включить режим 'тепло' на среднюю мощность (большой угол вправо)"
        else:
            action = "Включить режим 'тепло' на полную мощность (очень большой угол вправо)"
        
        result_text += f"Действие: {action}\n"
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', result_text)
        
        # Строим графики
        self.figure.clear()
        
        # Создаем subplots
        ax1 = self.figure.add_subplot(221)
        ax2 = self.figure.add_subplot(222)
        ax3 = self.figure.add_subplot(223)
        ax4 = self.figure.add_subplot(224)
        
        # График 1: Функции принадлежности x1
        x1_vals = np.linspace(0, 35, 500)
        for term in self.x1_params.keys():
            mu = np.array([self.get_membership(x, term, 'x1') for x in x1_vals])
            ax1.plot(x1_vals, mu, label=term, linewidth=2)
        ax1.axvline(x=x1, color='k', linestyle='--', alpha=0.5, linewidth=2)
        ax1.set_xlabel('Температура, °C')
        ax1.set_ylabel('μ(x1)')
        ax1.set_title('ФП температуры воздуха')
        ax1.legend(loc='upper right', fontsize=8)
        ax1.grid(True, alpha=0.3)
        
        # График 2: Функции принадлежности x2
        x2_vals = np.linspace(-1, 1, 500)
        for term in self.x2_params.keys():
            mu = np.array([self.get_membership(x, term, 'x2') for x in x2_vals])
            ax2.plot(x2_vals, mu, label=term, linewidth=2)
        ax2.axvline(x=x2, color='k', linestyle='--', alpha=0.5, linewidth=2)
        ax2.set_xlabel('Скорость изменения, °C/мин')
        ax2.set_ylabel('μ(x2)')
        ax2.set_title('ФП скорости изменения')
        ax2.legend(loc='upper right', fontsize=8)
        ax2.grid(True, alpha=0.3)
        
        # График 3: Функции принадлежности выхода
        for term in self.y_params.keys():
            mu = np.array([self.get_membership(y, term, 'y') for y in y_vals])
            ax3.plot(y_vals, mu, label=term, alpha=0.7, linewidth=1.5)
        ax3.set_xlabel('Угол поворота, °')
        ax3.set_ylabel('μ(y)')
        ax3.set_title('ФП угла поворота регулятора')
        ax3.grid(True, alpha=0.3)
        
        # График 4: Результирующая ФП и дефаззификация
        ax4.plot(y_vals, aggregated, 'r-', linewidth=2, label='Результирующая ФП')
        ax4.fill_between(y_vals, 0, aggregated, alpha=0.3)
        ax4.axvline(x=y_result, color='g', linestyle='--', linewidth=2, 
                   label=f'Результат: {y_result:.1f}°')
        ax4.set_xlabel('Угол поворота, °')
        ax4.set_ylabel('μ(y)')
        ax4.set_title(f'Дефаззификация ({self.defuzz_method.get()})')
        ax4.legend(loc='upper right')
        ax4.grid(True, alpha=0.3)
        
        self.figure.tight_layout()
        self.canvas.draw()
        
        # Сохраняем результаты для сравнения
        if algorithm == "Мамдани":
            self.mamdani_result = (y_vals, aggregated, y_result, active_rules)
        else:
            self.larsen_result = (y_vals, aggregated, y_result, active_rules)
    
    def compare_algorithms(self):
        """Сравнение алгоритмов Мамдани и Ларсена"""
        if not hasattr(self, 'mamdani_result') or not hasattr(self, 'larsen_result'):
            messagebox.showwarning("Предупреждение", "Сначала выполните оба алгоритма!")
            return
        
        y_vals_m, aggregated_m, y_result_m, rules_m = self.mamdani_result
        y_vals_l, aggregated_l, y_result_l, rules_l = self.larsen_result
        
        # Формируем текст сравнения
        result_text = "СРАВНЕНИЕ АЛГОРИТМОВ МАМДАНИ И ЛАРСЕНА\n"
        result_text += "="*50 + "\n\n"
        
        result_text += f"Входные значения:\n"
        result_text += f"  x1* = {self.x1_var.get()} °C\n"
        result_text += f"  x2* = {self.x2_var.get()} °C/мин\n\n"
        
        result_text += f"Результаты дефаззификации:\n"
        result_text += f"  Алгоритм Мамдани: y* = {y_result_m:.2f}°\n"
        result_text += f"  Алгоритм Ларсена:  y* = {y_result_l:.2f}°\n"
        result_text += f"  Разница: {abs(y_result_m - y_result_l):.2f}°\n\n"
        
        # Сравнение свойств
        max_m = np.max(aggregated_m) if len(aggregated_m) > 0 else 0
        max_l = np.max(aggregated_l) if len(aggregated_l) > 0 else 0
        area_m = np.trapz(aggregated_m, y_vals_m) if len(aggregated_m) > 0 else 0
        area_l = np.trapz(aggregated_l, y_vals_l) if len(aggregated_l) > 0 else 0
        
        result_text += "Свойства результирующих ФП:\n"
        result_text += f"  Максимум: Мамдани={max_m:.3f}, Ларсен={max_l:.3f}\n"
        result_text += f"  Площадь: Мамдани={area_m:.3f}, Ларсен={area_l:.3f}\n\n"
        
        # Сравнение активных правил
        result_text += "Активные правила:\n"
        result_text += f"  Мамдани: {len(rules_m)} правил\n"
        result_text += f"  Ларсен:  {len(rules_l)} правил\n\n"
        
        # Выводы
        result_text += "ВЫВОДЫ:\n"
        result_text += "1. Алгоритм Мамдани использует MIN-активизацию,\n"
        result_text += "   что приводит к 'обрезанию' ФП вывода\n"
        result_text += "2. Алгоритм Ларсена использует PROD-активизацию,\n"
        result_text += "   что приводит к масштабированию ФП вывода\n"
        result_text += "3. MIN-активизация дает более 'резкие' результаты,\n"
        result_text += "   PROD-активизация дает более 'плавные' результаты\n"
        result_text += "4. Для данной задачи оба алгоритма дают схожие результаты\n"
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', result_text)
        
        # Строим график сравнения
        self.figure.clear()
        
        ax1 = self.figure.add_subplot(121)
        ax2 = self.figure.add_subplot(122)
        
        # График 1: Сравнение результирующих ФП
        ax1.plot(y_vals_m, aggregated_m, 'b-', linewidth=2, label='Мамдани')
        ax1.plot(y_vals_l, aggregated_l, 'r-', linewidth=2, label='Ларсен')
        ax1.fill_between(y_vals_m, 0, aggregated_m, alpha=0.3)
        ax1.fill_between(y_vals_l, 0, aggregated_l, alpha=0.3)
        ax1.axvline(x=y_result_m, color='b', linestyle='--', alpha=0.7, 
                   label=f'Мамдани: {y_result_m:.1f}°')
        ax1.axvline(x=y_result_l, color='r', linestyle='--', alpha=0.7, 
                   label=f'Ларсен: {y_result_l:.1f}°')
        ax1.set_xlabel('Угол поворота, °')
        ax1.set_ylabel('μ(y)')
        ax1.set_title('Сравнение результирующих ФП')
        ax1.legend(loc='upper right')
        ax1.grid(True, alpha=0.3)
        
        # График 2: Разница между ФП
        diff = aggregated_m - aggregated_l
        ax2.plot(y_vals_m, diff, 'g-', linewidth=2)
        ax2.fill_between(y_vals_m, 0, diff, where=diff>=0, alpha=0.3, 
                        color='b', label='Мамдани > Ларсен')
        ax2.fill_between(y_vals_m, 0, diff, where=diff<0, alpha=0.3, 
                        color='r', label='Мамдани < Ларсен')
        ax2.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        ax2.set_xlabel('Угол поворота, °')
        ax2.set_ylabel('Разница μ(y)')
        ax2.set_title('Разница между алгоритмами')
        ax2.legend(loc='upper right')
        ax2.grid(True, alpha=0.3)
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def show_rule_base(self):
        """Показать базу правил"""
        rules_text = "БАЗА ПРАВИЛ СИСТЕМЫ УПРАВЛЕНИЯ КОНДИЦИОНЕРОМ\n"
        rules_text += "="*60 + "\n\n"
        
        rules_text += "Матрица правил (15 правил):\n"
        rules_text += "       NS      Z      PS\n"
        rules_text += "     +--------------------\n"
        
        # Создаем матрицу для отображения
        matrix = {
            'PB': ['NS', 'NM', 'NB'],
            'PS': ['Z', 'NS', 'NM'],
            'Z':  ['PS', 'Z', 'NS'],
            'NS': ['PM', 'PS', 'Z'],
            'NB': ['PB', 'PM', 'PS']
        }
        
        x2_order = ['NS', 'Z', 'PS']
        x1_order = ['PB', 'PS', 'Z', 'NS', 'NB']
        
        for x1 in x1_order:
            rules_text += f"{x1:3} | "
            for x2 in x2_order:
                output = self.rule_matrix.get((x1, x2), ' - ')
                rules_text += f"{output:5}"
            rules_text += "\n"
        
        rules_text += "\n\nПолный список продукционных правил:\n"
        for i, ((term1, term2), output) in enumerate(self.rule_matrix.items(), 1):
            rules_text += f"{i:2}. ЕСЛИ x1={term1} И x2={term2} ТО y={output}\n"
        
        rules_text += "\nОбозначения:\n"
        rules_text += "  x1 - температура: NB(очень холодная), NS(холодная), Z(нормальная),\n"
        rules_text += "       PS(теплая), PB(очень теплая)\n"
        rules_text += "  x2 - скорость изменения: NS(отрицательная), Z(нулевая), PS(положительная)\n"
        rules_text += "  y - угол поворота: NB(очень большой влево), NM(большой влево),\n"
        rules_text += "       NS(небольшой влево), Z(выключить), PS(небольшой вправо),\n"
        rules_text += "       PM(большой вправо), PB(очень большой вправо)\n"
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', rules_text)
    
    def sugeno_algorithm(self):
        """Алгоритм Такаги-Сугено"""
        x = self.x_var.get()
        y = self.y_var.get()
        
        # Функции принадлежности из задания
        def mu_A1(x_val):
            """Среднее"""
            if 2 <= x_val <= 4:
                return (x_val - 2) / 2
            elif 4 < x_val <= 6:
                return (6 - x_val) / 2
            else:
                return 0.0
        
        def mu_A2(x_val):
            """Малое"""
            if 0 <= x_val <= 2:
                return x_val / 2
            elif 2 < x_val <= 4:
                return (4 - x_val) / 2
            else:
                return 0.0
        
        def mu_B1(y_val):
            """Среднее"""
            if 2 <= y_val <= 4:
                return (y_val - 2) / 2
            elif 4 < y_val <= 6:
                return (6 - y_val) / 2
            else:
                return 0.0
        
        def mu_B2(y_val):
            """Высокое"""
            if 4 <= y_val <= 8:
                return (y_val - 4) / 4
            elif 8 < y_val <= 12:
                return (12 - y_val) / 4
            else:
                return 0.0
        
        # 1. Фаззификация
        w1 = mu_A1(x)  # x = среднее
        w2 = mu_B1(y)  # y = среднее
        w3 = mu_A2(x)  # x = малое
        w4 = mu_B2(y)  # y = высокое
        
        # 2. Агрегирование (MIN)
        alpha1 = min(w1, w2)  # Правило 1
        alpha2 = min(w3, w4)  # Правило 2
        
        # 3. Активизация (вычисление значений заключений)
        z1 = 2 + x + 2 * y  # Заключение правила 1
        z2 = 2 + 2 * x + 3 * y  # Заключение правила 2
        
        # 4. Дефаззификация (взвешенное среднее)
        if alpha1 + alpha2 > 0:
            z = (alpha1 * z1 + alpha2 * z2) / (alpha1 + alpha2)
        else:
            z = 0
        
        # Отображение результатов
        result_text = "АЛГОРИТМ ТАКАГИ-СУГЕНО\n"
        result_text += "="*50 + "\n\n"
        
        result_text += f"Входные значения:\n"
        result_text += f"  x* = {x}\n"
        result_text += f"  y* = {y}\n\n"
        
        result_text += "Фаззификация:\n"
        result_text += f"  μ_A1(x*) = μ_среднее({x}) = {w1:.3f}\n"
        result_text += f"  μ_B1(y*) = μ_среднее({y}) = {w2:.3f}\n"
        result_text += f"  μ_A2(x*) = μ_малое({x}) = {w3:.3f}\n"
        result_text += f"  μ_B2(y*) = μ_высокое({y}) = {w4:.3f}\n\n"
        
        result_text += "Агрегирование (MIN):\n"
        result_text += f"  α1 = min(μ_A1, μ_B1) = min({w1:.3f}, {w2:.3f}) = {alpha1:.3f}\n"
        result_text += f"  α2 = min(μ_A2, μ_B2) = min({w3:.3f}, {w4:.3f}) = {alpha2:.3f}\n\n"
        
        result_text += "Активизация (вычисление заключений):\n"
        result_text += f"  z1 = 2 + x + 2y = 2 + {x} + 2*{y} = {z1:.3f}\n"
        result_text += f"  z2 = 2 + 2x + 3y = 2 + 2*{x} + 3*{y} = {z2:.3f}\n\n"
        
        result_text += "Дефаззификация (взвешенное среднее):\n"
        result_text += f"  z = (α1*z1 + α2*z2) / (α1 + α2)\n"
        result_text += f"    = ({alpha1:.3f}*{z1:.3f} + {alpha2:.3f}*{z2:.3f}) / ({alpha1:.3f} + {alpha2:.3f})\n"
        result_text += f"    = {z:.3f}\n\n"
        
        result_text += f"РЕЗУЛЬТАТ: z = {z:.3f}\n"
        
        self.result_text2.delete('1.0', tk.END)
        self.result_text2.insert('1.0', result_text)
        
        # Сохраняем для построения графиков
        self.sugeno_params = {
            'x': x, 'y': y, 'w1': w1, 'w2': w2, 'w3': w3, 'w4': w4,
            'alpha1': alpha1, 'alpha2': alpha2, 'z1': z1, 'z2': z2, 'z': z
        }
    
    def plot_sugeno(self):
        """Построение графиков для алгоритма Такаги-Сугено"""
        if not hasattr(self, 'sugeno_params'):
            messagebox.showwarning("Предупреждение", "Сначала выполните алгоритм!")
            return
        
        params = self.sugeno_params
        
        self.figure2.clear()
        
        # Создаем subplots
        ax1 = self.figure2.add_subplot(221)
        ax2 = self.figure2.add_subplot(222)
        ax3 = self.figure2.add_subplot(223)
        ax4 = self.figure2.add_subplot(224)
        
        # Функции принадлежности A1 и A2 (для x)
        x_vals = np.linspace(0, 6, 500)
        mu_A1_vals = []
        mu_A2_vals = []
        
        for xi in x_vals:
            if 2 <= xi <= 4:
                mu_A1_vals.append((xi - 2) / 2)
            elif 4 < xi <= 6:
                mu_A1_vals.append((6 - xi) / 2)
            else:
                mu_A1_vals.append(0.0)
            
            if 0 <= xi <= 2:
                mu_A2_vals.append(xi / 2)
            elif 2 < xi <= 4:
                mu_A2_vals.append((4 - xi) / 2)
            else:
                mu_A2_vals.append(0.0)
        
        ax1.plot(x_vals, mu_A1_vals, 'b-', label='A1: среднее', linewidth=2)
        ax1.plot(x_vals, mu_A2_vals, 'r-', label='A2: малое', linewidth=2)
        ax1.axvline(x=params['x'], color='k', linestyle='--', alpha=0.7, linewidth=2)
        ax1.axhline(y=params['w1'], color='b', linestyle=':', alpha=0.5)
        ax1.axhline(y=params['w3'], color='r', linestyle=':', alpha=0.5)
        ax1.set_xlabel('x')
        ax1.set_ylabel('μ(x)')
        ax1.set_title('ФП для входной переменной x')
        ax1.legend(loc='upper right')
        ax1.grid(True, alpha=0.3)
        
        # Функции принадлежности B1 и B2 (для y)
        y_vals = np.linspace(0, 12, 500)
        mu_B1_vals = []
        mu_B2_vals = []
        
        for yi in y_vals:
            if 2 <= yi <= 4:
                mu_B1_vals.append((yi - 2) / 2)
            elif 4 < yi <= 6:
                mu_B1_vals.append((6 - yi) / 2)
            else:
                mu_B1_vals.append(0.0)
            
            if 4 <= yi <= 8:
                mu_B2_vals.append((yi - 4) / 4)
            elif 8 < yi <= 12:
                mu_B2_vals.append((12 - yi) / 4)
            else:
                mu_B2_vals.append(0.0)
        
        ax2.plot(y_vals, mu_B1_vals, 'b-', label='B1: среднее', linewidth=2)
        ax2.plot(y_vals, mu_B2_vals, 'r-', label='B2: высокое', linewidth=2)
        ax2.axvline(x=params['y'], color='k', linestyle='--', alpha=0.7, linewidth=2)
        ax2.axhline(y=params['w2'], color='b', linestyle=':', alpha=0.5)
        ax2.axhline(y=params['w4'], color='r', linestyle=':', alpha=0.5)
        ax2.set_xlabel('y')
        ax2.set_ylabel('μ(y)')
        ax2.set_title('ФП для входной переменной y')
        ax2.legend(loc='upper right')
        ax2.grid(True, alpha=0.3)
        
        # График степеней активизации правил
        labels = ['Правило 1', 'Правило 2']
        alphas = [params['alpha1'], params['alpha2']]
        
        bars = ax3.bar(labels, alphas, color=['blue', 'red'], alpha=0.7, edgecolor='black')
        ax3.set_ylabel('Степень истинности α')
        ax3.set_title('Активизация правил')
        ax3.grid(True, alpha=0.3, axis='y')
        
        # Добавляем значения на столбцы
        for bar, alpha in zip(bars, alphas):
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                    f'{alpha:.3f}', ha='center', va='bottom')
        
        # График результатов
        z_values = [params['z1'], params['z2'], params['z']]
        z_labels = ['z1 (заключение 1)', 'z2 (заключение 2)', 'z (результат)']
        colors = ['blue', 'red', 'green']
        
        bars2 = ax4.bar(z_labels, z_values, color=colors, alpha=0.7, edgecolor='black')
        ax4.set_ylabel('Значение')
        ax4.set_title('Результаты активизации и вывод')
        ax4.grid(True, alpha=0.3, axis='y')
        
        # Добавляем значения на столбцы
        for bar, value in zip(bars2, z_values):
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                    f'{value:.3f}', ha='center', va='bottom', fontsize=9)
        
        self.figure2.tight_layout()
        self.canvas2.draw()

# ============================================
# ГЛАВНОЕ ПРИЛОЖЕНИЕ
# ============================================

class MainApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Практикум по методам искусственного интеллекта")
        self.root.geometry("1200x600")
        
        # Создаем главное меню
        self.create_menu()
        
        # Заголовок
        title_frame = ttk.Frame(root)
        title_frame.pack(fill='x', padx=10, pady=10)
        
        title = tk.Label(title_frame, text="ПРАКТИКУМ ПО МЕТОДАМ ИСКУССТВЕННОГО ИНТЕЛЛЕКТА", 
                        font=('Arial', 16, 'bold'))
        title.pack()
        
        subtitle = tk.Label(title_frame, text="Нечеткие множества и алгоритмы нечеткого логического вывода", 
                           font=('Arial', 12))
        subtitle.pack(pady=5)
        
        # Кнопки выбора лабораторной работы
        button_frame = ttk.Frame(root)
        button_frame.pack(expand=True, padx=50, pady=50)
        
        btn_style = {'font': ('Arial', 12, 'bold'), 'width': 40, 'height': 3}
        
        btn_lab1 = tk.Button(button_frame, text="Лабораторная работа №1\nНечеткие множества", 
                            command=self.open_lab1, bg='lightblue', **btn_style)
        btn_lab1.pack(pady=10)
        
        btn_lab2 = tk.Button(button_frame, text="Лабораторная работа №2\nАлгоритмы нечеткого логического вывода", 
                            command=self.open_lab2, bg='lightgreen', **btn_style)
        btn_lab2.pack(pady=10)
        
        # Информация о варианте
        info_frame = ttk.Frame(root)
        info_frame.pack(fill='x', padx=10, pady=10)
        
        info_text = "ВЫПОЛНЕНИЕ ПРАКТИЧЕСКИХ РАБОТ\n"
        info_text += "Вариант 1 по всем заданиям\n"
        info_text += "Студент: Александров Руслан\n"
        info_text += "Группа: ИВТм-25"
        
        info_label = tk.Label(info_frame, text=info_text, font=('Arial', 10), 
                             justify=tk.LEFT, relief=tk.SUNKEN, padx=10, pady=10)
        info_label.pack()
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Меню "Файл"
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Выход", command=self.root.quit)
        
        # Меню "Лабораторные работы"
        lab_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Лабораторные работы", menu=lab_menu)
        lab_menu.add_command(label="Лаб. работа №1", command=self.open_lab1)
        lab_menu.add_command(label="Лаб. работа №2", command=self.open_lab2)
        
        # Меню "Справка"
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Справка", menu=help_menu)
        help_menu.add_command(label="О программе", command=self.show_about)
    
    def open_lab1(self):
        lab1_window = tk.Toplevel(self.root)
        app = FuzzySetLab1(lab1_window)
    
    def open_lab2(self):
        lab2_window = tk.Toplevel(self.root)
        app = FuzzyLogicLab2(lab2_window)
    
    def show_about(self):
        about_text = "Практикум по методам искусственного интеллекта\n\n"
        about_text += "Версия 1.0\n"
        about_text += "Разработано для выполнения практических работ:\n"
        about_text += "1. Нечеткие множества\n"
        about_text += "2. Алгоритмы нечеткого логического вывода\n\n"
        about_text += "Все задания выполняются для варианта №1"
        
        messagebox.showinfo("О программе", about_text)


# ============================================
# ЗАПУСК ПРИЛОЖЕНИЯ
# ============================================

if __name__ == "__main__":
    root = tk.Tk()
    app = MainApplication(root)
    root.mainloop()