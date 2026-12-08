"""
Виртуальный экскурсовод по интерактивному музею (версия с картинками).
Три зала: исторический, научный, художественный.

Нужен только Python 3 (Tkinter входит в стандартную установку).
Все иллюстрации рисуются прямо в программе, отдельные файлы не нужны.

Необязательно: если положить рядом с программой папку images с файлами
birch.png, cannon.png, rosetta.png, table.png, dna.png, sputnik.png,
mona.png, starry.png, wave.png (размер 300x240), то вместо рисунков
будут показаны эти картинки.
"""

import math
import os
import random
import tkinter as tk

# Папка программы (если среда не знает __file__, берём текущую папку)
try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:
    BASE_DIR = os.getcwd()

# ---------- ЦВЕТА И ШРИФТ ----------
BG = "#1f1d2b"          # фон окна
HEADER = "#161422"      # верхняя панель
CARD = "#2d2a45"        # карточки и кнопки
CARD_HOVER = "#3d3963"  # кнопка при наведении мыши
TEXT = "#f2efe6"        # основной текст
MUTED = "#a9a5c0"       # второстепенный текст
GOLD = "#e5b94e"        # золотой акцент
GOOD = "#7bd88f"        # правильный ответ
BAD = "#f08080"         # неправильный ответ
FONT = "Arial"
LETTERS = ["А", "Б", "В", "Г"]

# ---------- ДАННЫЕ МУЗЕЯ ----------
# Для каждого зала: название, цвет, значок, экспонаты, факт и вопросы.
# Экспонат: (код рисунка, название, описание).
HALLS = {
    "history": {
        "title": "Исторический зал",
        "color": "#e0a458",
        "icon": "rosetta",
        "exhibits": [
            ("birch", "Берестяная грамота",
             "Письма на коре берёзы, которые писали в Древней Руси. "
             "Первую грамоту нашли в Великом Новгороде в 1951 году."),
            ("cannon", "Царь-пушка",
             "Огромное орудие, отлитое в 1586 году мастером Андреем Чоховым. "
             "Сегодня стоит на территории Московского Кремля."),
            ("rosetta", "Розеттский камень",
             "Каменная плита с одним текстом на трёх письменностях. "
             "Благодаря ей Шампольон смог прочитать египетские иероглифы."),
        ],
        "fact": "Среди новгородских грамот есть рисунки и записи мальчика "
                "Онфима, который жил в XIII веке. Это почти как школьная тетрадь!",
        "questions": [
            {"q": "В каком городе нашли первые берестяные грамоты?",
             "options": ["Великий Новгород", "Киев", "Рязань", "Казань"],
             "answer": "Великий Новгород"},
            {"q": "Кто отлил Царь-пушку?",
             "options": ["Андрей Чохов", "Иван Фёдоров", "Андрей Рублёв", "Пётр Первый"],
             "answer": "Андрей Чохов"},
            {"q": "Кто расшифровал египетские иероглифы с помощью Розеттского камня?",
             "options": ["Жан-Франсуа Шампольон", "Говард Картер", "Генрих Шлиман", "Тутанхамон"],
             "answer": "Жан-Франсуа Шампольон"},
            {"q": "На чём писали древнерусские грамоты, найденные в Новгороде?",
             "options": ["На бересте", "На бумаге", "На стекле", "На железе"],
             "answer": "На бересте"},
        ],
    },
    "science": {
        "title": "Научный зал",
        "color": "#5fb3e8",
        "icon": "sputnik",
        "exhibits": [
            ("table", "Таблица Менделеева",
             "Периодическая система химических элементов, созданная "
             "Дмитрием Ивановичем Менделеевым в 1869 году."),
            ("dna", "Модель ДНК",
             "Молекула, в которой записана наследственная информация. "
             "Её строение (двойную спираль) описали Уотсон и Крик в 1953 году."),
            ("sputnik", "Спутник-1",
             "Первый в мире искусственный спутник Земли. "
             "Запущен в СССР 4 октября 1957 года и открыл космическую эру."),
        ],
        "fact": "Менделеев оставил в таблице пустые клетки для ещё не открытых "
                "элементов и верно предсказал их свойства. Позже были открыты "
                "галлий, скандий и германий.",
        "questions": [
            {"q": "Кто создал периодическую таблицу химических элементов?",
             "options": ["Д. И. Менделеев", "М. В. Ломоносов", "А. Эйнштейн", "И. Ньютон"],
             "answer": "Д. И. Менделеев"},
            {"q": "Какую форму имеет молекула ДНК?",
             "options": ["Двойная спираль", "Куб", "Прямая линия", "Круг"],
             "answer": "Двойная спираль"},
            {"q": "В каком году запустили первый искусственный спутник Земли?",
             "options": ["1957", "1961", "1969", "1945"],
             "answer": "1957"},
            {"q": "Как назывался первый искусственный спутник Земли?",
             "options": ["Спутник-1", "Восток-1", "Союз", "Мир"],
             "answer": "Спутник-1"},
        ],
    },
    "art": {
        "title": "Художественный зал",
        "color": "#e56b8f",
        "icon": "starry",
        "exhibits": [
            ("mona", "«Мона Лиза»",
             "Портрет работы Леонардо да Винчи, написанный в начале XVI века. "
             "Хранится в Лувре в Париже."),
            ("starry", "«Звёздная ночь»",
             "Картина Винсента Ван Гога 1889 года с яркими вихрями на небе."),
            ("wave", "«Девятый вал»",
             "Морской пейзаж Ивана Айвазовского (1850 год) о людях, "
             "переживших страшный шторм."),
        ],
        "fact": "Иван Айвазовский за свою жизнь написал около 6000 картин, "
                "и большинство из них посвящено морю.",
        "questions": [
            {"q": "Кто написал «Мону Лизу»?",
             "options": ["Леонардо да Винчи", "Рафаэль", "Пикассо", "Рембрандт"],
             "answer": "Леонардо да Винчи"},
            {"q": "Какой художник создал картину «Девятый вал»?",
             "options": ["Иван Айвазовский", "Илья Репин", "Иван Шишкин", "Василий Суриков"],
             "answer": "Иван Айвазовский"},
            {"q": "В каком музее хранится «Мона Лиза»?",
             "options": ["В Лувре", "В Эрмитаже", "В Третьяковской галерее", "В Прадо"],
             "answer": "В Лувре"},
            {"q": "Кто автор картины «Звёздная ночь»?",
             "options": ["Винсент Ван Гог", "Клод Моне", "Сальвадор Дали", "Пабло Пикассо"],
             "answer": "Винсент Ван Гог"},
        ],
    },
}


# ====================================================================
#                     РИСУНКИ ЭКСПОНАТОВ (холст 300x240)
# ====================================================================

def draw_birch(c):
    """Берестяная грамота."""
    c.config(bg="#4f6f4f")
    c.create_rectangle(70, 40, 230, 200, fill="#ecd3a0", outline="#b08a4e", width=2)
    # свёрнутые края свитка
    c.create_oval(55, 40, 85, 200, fill="#d9b878", outline="#b08a4e", width=2)
    c.create_oval(215, 40, 245, 200, fill="#d9b878", outline="#b08a4e", width=2)
    # "буквы" - зигзаги
    for y in range(65, 190, 18):
        points = []
        x = 100
        while x <= 200:
            points += [x, y + (-4 if (x // 10) % 2 else 4)]
            x += 10
        c.create_line(points, fill="#5a3b1e", width=2)


def draw_cannon(c):
    """Царь-пушка."""
    c.config(bg="#8fb4d9")
    c.create_rectangle(0, 200, 300, 240, fill="#6b8e4e", outline="")
    # лафет и колёса
    c.create_rectangle(50, 170, 230, 188, fill="#5a3b1e", outline="#3b2412", width=2)
    for x in (90, 190):
        c.create_oval(x - 26, 174, x + 26, 226, fill="#8b5a2b", outline="#3b2412", width=5)
        c.create_oval(x - 5, 195, x + 5, 205, fill="#3b2412", outline="")
    # ствол
    c.create_polygon(40, 130, 240, 105, 240, 165, 40, 160,
                     fill="#8a6a2f", outline="#4d3a16", width=3)
    c.create_rectangle(232, 100, 250, 170, fill="#6e5424", outline="#4d3a16", width=3)
    for x in (80, 130, 180):
        c.create_line(x, 125 - (x - 40) // 8, x, 163, fill="#4d3a16", width=3)
    # ядра
    c.create_oval(250, 211, 272, 233, fill="#333333", outline="")
    c.create_oval(274, 211, 296, 233, fill="#333333", outline="")
    c.create_oval(262, 190, 284, 212, fill="#333333", outline="")


def draw_rosetta(c):
    """Розеттский камень."""
    c.config(bg="#caa86a")
    c.create_polygon(75, 210, 85, 60, 120, 35, 175, 42, 215, 35, 235, 75, 225, 210,
                     fill="#5c5c63", outline="#3a3a3f", width=3)
    light = "#b9b9c2"
    # верхняя часть: иероглифы
    for r, y in enumerate((68, 92)):
        for k in range(5):
            x = 105 + k * 24
            shape = (r + k) % 3
            if shape == 0:
                c.create_oval(x, y, x + 14, y + 10, outline=light, width=2)
                c.create_oval(x + 5, y + 3, x + 9, y + 7, fill=light, outline="")
            elif shape == 1:
                c.create_polygon(x, y + 12, x + 7, y, x + 14, y + 12, outline=light, fill="")
            else:
                c.create_line(x, y + 6, x + 4, y, x + 9, y + 10, x + 14, y + 4,
                              fill=light, width=2)
    c.create_line(90, 118, 230, 118, fill="#3a3a3f", width=2)
    # средняя часть: зигзаги
    for y in (130, 146):
        points = []
        for x in range(100, 221, 10):
            points += [x, y + (-4 if (x // 10) % 2 else 4)]
        c.create_line(points, fill=light, width=2)
    c.create_line(90, 160, 230, 160, fill="#3a3a3f", width=2)
    # нижняя часть: ровные строки
    for y in (172, 184, 196):
        c.create_line(100, y, 215, y, fill=light, width=2, dash=(6, 3))


def draw_table(c):
    """Таблица Менделеева."""
    c.config(bg="#223a5e")
    c.create_text(150, 24, text="Периодическая система", fill=TEXT, font=(FONT, 13, "bold"))
    symbols = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "?"]
    colors = ["#e56b6b", "#e5b94e", "#6bc4a6", "#6ba8e5"]
    for i, s in enumerate(symbols):
        x = 38 + (i % 4) * 56
        y = 50 + (i // 4) * 50
        if s == "?":
            c.create_rectangle(x, y, x + 52, y + 46, outline=TEXT, width=2, dash=(4, 3))
            c.create_text(x + 26, y + 23, text="?", fill=TEXT, font=(FONT, 20, "bold"))
        else:
            c.create_rectangle(x, y, x + 52, y + 46, fill=colors[i % 4], outline="")
            c.create_text(x + 26, y + 23, text=s, fill="#1f1d2b", font=(FONT, 18, "bold"))
    c.create_text(150, 215, text="пустая клетка - ещё не открытый элемент",
                  fill=MUTED, font=(FONT, 9))


def draw_dna(c):
    """Двойная спираль ДНК."""
    c.config(bg="#10243f")
    first, second = [], []
    for x in range(30, 271, 4):
        wave = 55 * math.sin((x - 30) / 22)
        first += [x, 120 + wave]
        second += [x, 120 - wave]
        if x % 12 == 6:
            c.create_line(x, 120 + wave, x, 120 - wave, fill="#8fa8c8", width=2)
    c.create_line(first, fill="#ff6b9d", width=5, smooth=True)
    c.create_line(second, fill="#4fd1c5", width=5, smooth=True)


def draw_sputnik(c):
    """Спутник-1."""
    c.config(bg="#0b1026")
    rnd = random.Random(1)
    for _ in range(40):
        x, y = rnd.randint(0, 300), rnd.randint(0, 200)
        c.create_oval(x, y, x + 2, y + 2, fill="#ffffff", outline="")
    c.create_oval(-60, 200, 360, 520, fill="#2c6bbf", outline="#6fb1ff", width=3)
    c.create_oval(20, 60, 280, 190, outline="#3b4a7a", dash=(4, 4))
    # антенны
    for (x1, y1, x2, y2) in [(148, 98, 50, 55), (145, 106, 40, 95),
                             (145, 114, 40, 125), (148, 122, 50, 165)]:
        c.create_line(x1, y1, x2, y2, fill="#d0d0d8", width=3)
    # корпус
    c.create_oval(138, 78, 202, 142, fill="#c8ccd4", outline="#8c909a", width=3)
    c.create_oval(152, 88, 170, 102, fill="#ffffff", outline="")


def draw_mona(c):
    """Мона Лиза (упрощённо)."""
    c.config(bg="#2d2a45")
    c.create_rectangle(60, 15, 240, 225, fill="#c9a227", outline="#8a6d12", width=3)
    c.create_rectangle(72, 27, 228, 213, fill="#7a8a5a", outline="#5a4a12", width=2)
    c.create_rectangle(72, 27, 228, 100, fill="#9fb5a0", outline="")
    c.create_line(72, 100, 110, 85, 150, 95, 190, 80, 228, 90,
                  fill="#c9d6c0", width=3, smooth=True)
    # фигура
    c.create_polygon(95, 213, 105, 155, 130, 140, 170, 140, 195, 155, 205, 213,
                     fill="#2e2a22", outline="")
    c.create_oval(115, 65, 185, 160, fill="#3a2a1a", outline="")
    c.create_oval(125, 72, 175, 135, fill="#e0b98c", outline="")
    c.create_oval(137, 95, 144, 101, fill="#3a2a1a", outline="")
    c.create_oval(156, 95, 163, 101, fill="#3a2a1a", outline="")
    c.create_arc(138, 106, 162, 126, start=200, extent=140, style="arc",
                 outline="#8a4a3a", width=2)


def draw_starry(c):
    """Звёздная ночь."""
    c.config(bg="#1b2a6b")
    # вихри на небе
    for cx, cy in [(100, 65), (210, 95)]:
        for k, r in enumerate((38, 27, 16)):
            c.create_arc(cx - r, cy - r, cx + r, cy + r, start=30 + k * 70,
                         extent=290, style="arc", outline="#f4d35e", width=3)
    # луна и звёзды
    c.create_oval(247, 17, 283, 53, fill="#ffe27a", outline="#fff2a8", width=3)
    for x, y in [(40, 30), (150, 25), (255, 85), (55, 110)]:
        c.create_oval(x - 9, y - 9, x + 9, y + 9, outline="#f4d35e")
        c.create_oval(x - 4, y - 4, x + 4, y + 4, fill="#fff2a8", outline="")
    # холмы, деревня, кипарис
    c.create_polygon(0, 190, 80, 165, 160, 185, 300, 170, 300, 240, 0, 240,
                     fill="#0f1a3f", outline="", smooth=True)
    for x in (110, 140, 170, 240):
        c.create_rectangle(x, 195, x + 16, 210, fill="#2a3566", outline="")
        c.create_rectangle(x + 6, 199, x + 10, 205, fill="#ffe27a", outline="")
    c.create_rectangle(205, 180, 219, 215, fill="#2a3566", outline="")
    c.create_polygon(203, 180, 212, 160, 221, 180, fill="#2a3566", outline="")
    c.create_polygon(35, 240, 25, 150, 40, 90, 55, 150, 45, 240,
                     fill="#12301f", outline="", smooth=True)


def draw_wave(c):
    """Девятый вал."""
    c.config(bg="#f0a860")
    c.create_rectangle(0, 0, 300, 45, fill="#f5c28a", outline="")
    c.create_rectangle(0, 45, 300, 90, fill="#f0a860", outline="")
    c.create_rectangle(0, 90, 300, 140, fill="#e88a4a", outline="")
    c.create_oval(55, 35, 111, 91, fill="#fff0b0", outline="")
    # море
    c.create_polygon(0, 150, 50, 140, 100, 155, 150, 130, 200, 80, 240, 55,
                     270, 70, 300, 110, 300, 240, 0, 240,
                     fill="#1f6f78", outline="", smooth=True)
    c.create_line(200, 82, 235, 58, 265, 68, fill="#e8f6f0", width=4, smooth=True)
    c.create_oval(228, 52, 250, 62, fill="#e8f6f0", outline="")
    # плот с людьми
    c.create_rectangle(95, 142, 150, 150, fill="#7a4a1e", outline="#3b2412", width=2)
    c.create_line(122, 142, 122, 100, fill="#3b2412", width=3)
    for x in (102, 112, 134, 142):
        c.create_line(x, 142, x, 130, fill="#f2e3c9", width=3)
        c.create_oval(x - 3, 123, x + 3, 129, fill="#f2e3c9", outline="")
    c.create_polygon(122, 102, 122, 125, 108, 118, fill="#f2e3c9", outline="")


def draw_bulb(c):
    """Лампочка для интересного факта."""
    c.config(bg=CARD)
    for angle in range(0, 360, 45):
        if angle == 90:
            continue
        a = math.radians(angle)
        c.create_line(150 + 80 * math.cos(a), 95 + 80 * math.sin(a),
                      150 + 105 * math.cos(a), 95 + 105 * math.sin(a),
                      fill=GOLD, width=4)
    c.create_oval(100, 40, 200, 150, fill="#ffe27a", outline=GOLD, width=3)
    c.create_rectangle(125, 148, 175, 185, fill="#b5b8c4", outline="#7a7d8a", width=2)
    c.create_line(125, 160, 175, 160, fill="#7a7d8a", width=2)
    c.create_line(125, 172, 175, 172, fill="#7a7d8a", width=2)
    c.create_arc(135, 175, 165, 200, start=180, extent=180, fill="#7a7d8a", outline="")


DRAWERS = {
    "birch": draw_birch, "cannon": draw_cannon, "rosetta": draw_rosetta,
    "table": draw_table, "dna": draw_dna, "sputnik": draw_sputnik,
    "mona": draw_mona, "starry": draw_starry, "wave": draw_wave,
}


def draw_facade(c):
    """Фасад музея для главного меню."""
    stone = "#d9d2c0"
    c.create_polygon(230, 42, 430, 6, 630, 42, fill=GOLD, outline="")
    c.create_oval(418, 22, 442, 38, fill=BG, outline="")
    c.create_rectangle(230, 42, 630, 54, fill=stone, outline="")
    for i in range(6):
        x = 250 + i * 66
        c.create_rectangle(x, 54, x + 24, 100, fill=stone, outline="")
    c.create_rectangle(215, 100, 645, 108, fill=stone, outline="")
    c.create_rectangle(200, 108, 660, 116, fill="#b8b09c", outline="")


def draw_medal(c, color):
    """Медаль для итоговой страницы."""
    c.create_polygon(60, 8, 95, 8, 115, 85, 80, 85, fill="#d64545", outline="")
    c.create_polygon(140, 8, 105, 8, 85, 85, 120, 85, fill="#4575d6", outline="")
    c.create_oval(45, 70, 155, 180, fill=color, outline="#ffffff", width=3)
    c.create_oval(57, 82, 143, 168, outline="#ffffff", width=2)
    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        r = 30 if i % 2 == 0 else 13
        points += [100 + r * math.cos(angle), 125 + r * math.sin(angle)]
    c.create_polygon(points, fill="#fff6d0", outline="")


# ====================================================================
#                          КНОПКА С НАВЕДЕНИЕМ
# ====================================================================

class FlatButton(tk.Label):
    """Красивая плоская кнопка (на основе Label, одинаково выглядит везде)."""

    def __init__(self, parent, text, command=None, bg=CARD, hover=CARD_HOVER,
                 fg=TEXT, font=(FONT, 14), **kwargs):
        super().__init__(parent, text=text, bg=bg, fg=fg, font=font,
                         padx=20, pady=10, cursor="hand2", **kwargs)
        self.normal = bg
        self.hover = hover
        self.command = command
        self.active = True
        self.answer_text = ""
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<Button-1>", self.on_click)

    def on_enter(self, event):
        if self.active:
            self.config(bg=self.hover)

    def on_leave(self, event):
        if self.active:
            self.config(bg=self.normal)

    def on_click(self, event):
        if self.active and self.command:
            self.command()

    def lock(self):
        self.active = False
        self.config(cursor="arrow")


# ====================================================================
#                              ПРОГРАММА
# ====================================================================

class MuseumApp:
    def __init__(self, root):
        self.root = root
        root.title("Виртуальный музей")
        root.geometry("940x720")
        root.minsize(900, 700)
        root.configure(bg=BG)
        self.frame = None
        self.photo = None
        self.build_header()
        self.new_tour()

    # ---------- общие элементы ----------
    def build_header(self):
        bar = tk.Frame(self.root, bg=HEADER, height=56)
        bar.pack(fill="x")
        bar.pack_propagate(False)
        tk.Label(bar, text="ВИРТУАЛЬНЫЙ МУЗЕЙ", font=(FONT, 18, "bold"),
                 bg=HEADER, fg=GOLD).pack(side="left", padx=20)
        self.score_label = tk.Label(bar, text="", font=(FONT, 14, "bold"),
                                    bg=HEADER, fg=TEXT)
        self.score_label.pack(side="right", padx=20)

    def update_score(self):
        self.score_label.config(text=f"Баллы: {self.score} из {self.total}")

    def clear(self):
        """Очистить окно и создать новый чистый экран."""
        if self.frame is not None:
            self.frame.destroy()
        self.frame = tk.Frame(self.root, bg=BG)
        self.frame.pack(fill="both", expand=True, padx=30, pady=15)

    def text(self, text, size=14, bold=False, color=TEXT, pady=6):
        weight = "bold" if bold else "normal"
        tk.Label(self.frame, text=text, font=(FONT, size, weight), bg=BG,
                 fg=color, wraplength=820, justify="center").pack(pady=pady)

    # ---------- начало экскурсии ----------
    def new_tour(self):
        self.score = 0          # всего правильных ответов
        self.total = 0          # всего вопросов
        self.visited = []       # пройденные залы
        self.hall_results = {}  # результаты по залам
        self.update_score()
        self.show_menu()

    # ---------- главное меню ----------
    def show_menu(self):
        self.clear()
        facade = tk.Canvas(self.frame, width=860, height=122, bg=BG, highlightthickness=0)
        facade.pack()
        draw_facade(facade)

        self.text("Добро пожаловать в наш музей!", 24, True, GOLD, pady=(8, 2))
        self.text("Я ваш экскурсовод. Выберите зал, который хотите посетить.",
                  14, color=MUTED, pady=(0, 12))

        cards = tk.Frame(self.frame, bg=BG)
        cards.pack(pady=8)
        for key, hall in HALLS.items():
            self.make_card(cards, key, hall).pack(side="left", padx=10)

        if len(self.visited) == len(HALLS):
            self.text("Вы посетили все залы! Пора подвести итоги.", 14, True, GOOD)
        FlatButton(self.frame, "Завершить экскурсию", self.show_result,
                   bg="#5a2d3a", hover="#7a3b4d").pack(pady=14)

    def make_card(self, parent, key, hall):
        """Карточка зала с картинкой."""
        visited = key in self.visited
        card = tk.Frame(parent, bg=CARD, width=268, height=270)
        card.pack_propagate(False)

        stripe = tk.Frame(card, bg=hall["color"], height=6)
        stripe.pack(fill="x")
        icon = tk.Canvas(card, width=120, height=96, highlightthickness=0)
        icon.pack(pady=(16, 8))
        DRAWERS[hall["icon"]](icon)
        icon.scale("all", 0, 0, 0.4, 0.4)

        title = tk.Label(card, text=hall["title"], font=(FONT, 16, "bold"),
                         bg=CARD, fg=TEXT)
        title.pack()
        if visited:
            score, count = self.hall_results[key]
            info = f"Пройден ✓  ({score} из {count})"
            info_color = GOOD
        else:
            info = f"{len(hall['exhibits'])} экспоната · {len(hall['questions'])} вопроса"
            info_color = MUTED
        sub = tk.Label(card, text=info, font=(FONT, 11), bg=CARD, fg=info_color)
        sub.pack(pady=4)

        if not visited:
            for w in (card, stripe, icon, title, sub):
                w.config(cursor="hand2")
                w.bind("<Button-1>", lambda e, k=key: self.show_exhibit(k, 0))
            for w in (card, title, sub):
                w.bind("<Enter>", lambda e, ws=(card, title, sub): self.paint(ws, CARD_HOVER))
                w.bind("<Leave>", lambda e, ws=(card, title, sub): self.paint(ws, CARD))
            tk.Label(card, text="Нажмите, чтобы войти", font=(FONT, 10),
                     bg=CARD, fg=hall["color"]).pack(pady=(6, 0))
        return card

    def paint(self, widgets, color):
        for w in widgets:
            w.config(bg=color)

    # ---------- осмотр экспонатов ----------
    def show_exhibit(self, hall_key, i):
        hall = HALLS[hall_key]
        exhibits = hall["exhibits"]
        accent = hall["color"]

        self.clear()
        self.text(hall["title"], 22, True, accent, pady=(0, 2))

        row = tk.Frame(self.frame, bg=BG)
        row.pack(pady=14)
        pic = tk.Canvas(row, width=300, height=240, highlightthickness=3,
                        highlightbackground=accent)
        pic.pack(side="left", padx=18)
        right = tk.Frame(row, bg=BG)
        right.pack(side="left", padx=18)

        if i < len(exhibits):
            ex_id, name, description = exhibits[i]
            self.show_picture(pic, ex_id)
            head = f"Экспонат {i + 1} из {len(exhibits)}"
            title = name
            body = description
            button_text = "Далее  →"
            command = lambda: self.show_exhibit(hall_key, i + 1)
        else:
            draw_bulb(pic)
            head = "Интересный факт"
            title = "А вы знали?"
            body = hall["fact"]
            button_text = "Перейти к викторине  →"
            command = lambda: self.start_quiz(hall_key)

        tk.Label(right, text=head, font=(FONT, 12), bg=BG, fg=MUTED,
                 anchor="w").pack(anchor="w")
        tk.Label(right, text=title, font=(FONT, 22, "bold"), bg=BG, fg=TEXT,
                 wraplength=440, justify="left").pack(anchor="w", pady=(4, 10))
        tk.Label(right, text=body, font=(FONT, 15), bg=BG, fg=TEXT,
                 wraplength=440, justify="left").pack(anchor="w")

        FlatButton(self.frame, button_text, command, bg=accent, hover=TEXT,
                   fg=BG, font=(FONT, 15, "bold")).pack(pady=14)

    def show_picture(self, canvas, ex_id):
        """Рисунок экспоната (или PNG из папки images, если он есть)."""
        DRAWERS[ex_id](canvas)
        path = os.path.join(BASE_DIR, "images", ex_id + ".png")
        if os.path.exists(path):
            try:
                self.photo = tk.PhotoImage(file=path)
                canvas.delete("all")
                canvas.create_image(150, 120, image=self.photo)
            except tk.TclError:
                pass  # если файл не читается, остаётся нарисованная картинка

    # ---------- викторина ----------
    def start_quiz(self, hall_key):
        questions = HALLS[hall_key]["questions"][:]
        random.shuffle(questions)        # случайный порядок вопросов
        self.hall_score = 0
        self.show_question(hall_key, questions, 0)

    def show_question(self, hall_key, questions, i):
        if i == len(questions):
            self.finish_hall(hall_key, len(questions))
            return

        hall = HALLS[hall_key]
        q = questions[i]
        options = q["options"][:]
        random.shuffle(options)          # перемешиваем варианты ответов

        self.clear()
        self.text(f"{hall['title']}  ·  вопрос {i + 1} из {len(questions)}",
                  13, color=MUTED, pady=(0, 4))

        # полоска прогресса
        bar = tk.Canvas(self.frame, width=860, height=10, bg=CARD, highlightthickness=0)
        bar.pack()
        bar.create_rectangle(0, 0, 860 * i / len(questions), 10, fill=hall["color"], outline="")

        tk.Label(self.frame, text=q["q"], font=(FONT, 19, "bold"), bg=CARD, fg=TEXT,
                 wraplength=800, padx=20, pady=26).pack(fill="x", pady=16)

        grid = tk.Frame(self.frame, bg=BG)
        grid.pack()
        buttons = []
        for idx, option in enumerate(options):
            b = FlatButton(grid, f"{LETTERS[idx]}.  {option}", width=30, anchor="w")
            b.answer_text = option
            b.command = lambda o=option, bl=buttons: self.check_answer(
                hall_key, questions, i, o, bl)
            b.grid(row=idx // 2, column=idx % 2, padx=8, pady=8, sticky="ew")
            buttons.append(b)

        self.result_label = tk.Label(self.frame, text="", font=(FONT, 15, "bold"),
                                     bg=BG, fg=TEXT, wraplength=820)
        self.result_label.pack(pady=8)

    def check_answer(self, hall_key, questions, i, chosen, buttons):
        correct = questions[i]["answer"]
        self.total += 1

        # блокируем кнопки и подсвечиваем ответы
        for b in buttons:
            b.lock()
            if b.answer_text == correct:
                b.config(bg=GOOD, fg=BG)
            elif b.answer_text == chosen:
                b.config(bg=BAD, fg=BG)

        if chosen == correct:
            self.score += 1
            self.hall_score += 1
            self.result_label.config(text="Верно! +1 балл", fg=GOOD)
        else:
            self.result_label.config(text=f"Неверно. Правильный ответ: {correct}", fg=BAD)
        self.update_score()

        last = (i + 1 == len(questions))
        FlatButton(self.frame, "Завершить зал  →" if last else "Следующий вопрос  →",
                   lambda: self.show_question(hall_key, questions, i + 1),
                   bg=HALLS[hall_key]["color"], hover=TEXT, fg=BG,
                   font=(FONT, 14, "bold")).pack(pady=6)

    # ---------- конец зала ----------
    def finish_hall(self, hall_key, count):
        hall = HALLS[hall_key]
        self.visited.append(hall_key)
        self.hall_results[hall_key] = (self.hall_score, count)

        if self.hall_score == count:
            comment = "Блестяще! Вы настоящий знаток этого зала!"
        elif self.hall_score >= count / 2:
            comment = "Хороший результат!"
        else:
            comment = "Не расстраивайтесь, в других залах всё получится!"

        self.clear()
        self.text(hall["title"] + " пройден!", 24, True, hall["color"], pady=(30, 10))
        self.text(f"Правильных ответов в зале: {self.hall_score} из {count}", 18, pady=10)
        self.text(comment, 15, color=MUTED, pady=10)
        self.text(f"Всего баллов за экскурсию: {self.score} из {self.total}", 15, pady=10)
        FlatButton(self.frame, "Вернуться в главное меню", self.show_menu,
                   bg=hall["color"], hover=TEXT, fg=BG,
                   font=(FONT, 15, "bold")).pack(pady=24)

    # ---------- итоги ----------
    def show_result(self):
        self.clear()
        self.text("Экскурсия завершена", 24, True, GOLD, pady=(0, 6))

        if self.total == 0:
            self.text("Вы не успели пройти ни одной викторины. "
                      "Приходите ещё, мы будем рады!", 16, pady=40)
        else:
            percent = self.score / self.total * 100
            if percent >= 80:
                rank, color = "Знаток", "#e5b94e"
            elif percent >= 50:
                rank, color = "Любитель", "#c0c6d0"
            else:
                rank, color = "Новичок", "#cd7f32"

            if percent >= 90:
                mark = 5
            elif percent >= 70:
                mark = 4
            elif percent >= 50:
                mark = 3
            else:
                mark = 2

            medal = tk.Canvas(self.frame, width=200, height=190, bg=BG, highlightthickness=0)
            medal.pack()
            draw_medal(medal, color)
            self.text(f"Правильных ответов: {self.score} из {self.total} ({percent:.0f}%)", 17)
            self.text(f"Ваше звание: {rank}", 24, True, color, pady=4)
            self.text(f"Отметка: {mark}", 17)

        buttons = tk.Frame(self.frame, bg=BG)
        buttons.pack(pady=16)
        FlatButton(buttons, "Новая экскурсия", self.new_tour,
                   bg=GOLD, hover=TEXT, fg=BG, font=(FONT, 14, "bold")).pack(side="left", padx=8)
        FlatButton(buttons, "Выйти", self.root.destroy).pack(side="left", padx=8)


if __name__ == "__main__":
    window = tk.Tk()
    MuseumApp(window)
    window.mainloop()