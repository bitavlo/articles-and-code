import tkinter as tk
from tkinter import ttk

# ------------------------------
# تنظیمات ظاهری (پالت مینیمال)
# ------------------------------
PALETTE = {
    "bg": "#fbf7ef",         # کرم روشن - پس‌زمینه کلی
    "panel": "#f2eadf",      # پنل‌های داخلی
    "accent": "#6a4a3c",     # قهوه‌ای تیره - متن/عناوین
    "muted": "#9aa49a",      # سبز کم‌رنگ - دکمه‌های ثانویه
    "yes": "#b7d7b5",        # سبز ملایم - دکمه بله
    "no": "#f2b6b6",         # صورتی ملایم - دکمه خیر
    "control": "#e6e2db"     # خاکستری روشن - دکمه‌های کوچک
}

ANIMATION_MS = 500   # مدت کل انیمیشن fade بین سوال‌ها (انتخاب: 500ms)
FADE_STEPS = 25      # تعداد گام‌های دگرگونی برای fade (ANIMATION_MS / FADE_STEPS ≈ هر گام)
STEP_DELAY = ANIMATION_MS // (FADE_STEPS * 2)  # زمان بین تغییر آلفا (خارج و داخل)

# ------------------------------
# داده‌ها (سؤالات)
# ------------------------------
QUESTIONS = [
    {"text": "من از بودن در جمع انرژی می‌گیرم.", "dimension": "EI"},
    {"text": "در تصمیم‌گیری‌هایم بیشتر از تجربه‌ها استفاده می‌کنم.", "dimension": "SN"},
    {"text": "در تصمیم‌هایم بیشتر منطق برایم مهم است.", "dimension": "TF"},
    {"text": "دوست دارم کارها را از قبل برنامه‌ریزی کنم.", "dimension": "JP"},
    {"text": "وقتی تنها هستم احساس آرامش می‌کنم.", "dimension": "EI"},
    {"text": "به جزئیات بیش از ایده‌های کلی توجه می‌کنم.", "dimension": "SN"},
    {"text": "در برخورد با دیگران بیشتر از احساساتم استفاده می‌کنم.", "dimension": "TF"},
    {"text": "کارها را دیرتر انجام می‌دهم اما در لحظه بهترین تصمیم را می‌گیرم.", "dimension": "JP"}
]

DESCRIPTIONS = {
    "INTJ": "تحلیل‌گر و مستقل، عاشق برنامه‌ریزی بلندمدت.",
    "INTP": "تحلیل‌گر و خلاق، عاشق ایده‌های جدید.",
    "ENTJ": "رهبر ذاتی و هدف‌گرا.",
    "ENTP": "باهوش، کنجکاو و مبتکر.",
    "INFJ": "الهام‌بخش و ایده‌آل‌گرا.",
    "INFP": "احساساتی و خلاق، پیرو ارزش‌های شخصی.",
    "ENFJ": "رهبر دلسوز و اجتماعی.",
    "ENFP": "خلاق، پرانرژی و مشتاق زندگی.",
    "ISTJ": "وظیفه‌شناس و دقیق.",
    "ISFJ": "مسئولیت‌پذیر، مهربان و قابل اعتماد.",
    "ESTJ": "منظم، کارآمد و واقع‌گرا.",
    "ESFJ": "حمایتگر، اجتماعی و دلسوز.",
    "ISTP": "عمل‌گرا و منطقی.",
    "ISFP": "آرام، هنرمند و حساس.",
    "ESTP": "جسور، ماجراجو و پرانرژی.",
    "ESFP": "دوست‌داشتنی، خودجوش و شاد."
}

# ------------------------------
# کلاس اصلی اپلیکیشن
# ------------------------------
class MBTITestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("تست MBTI — مینیمال")
        self.root.geometry("580x420")
        self.root.configure(bg=PALETTE["bg"])
        self.root.resizable(False, False)

        # داده‌ها / وضعیت
        self.questions = QUESTIONS
        self.answers = [None] * len(self.questions)
        self.index = 0
        self.scores = None  # محاسبه در انتها از answers

        # ساختار UI
        self._build_header()
        self._build_progress()
        self._build_question_area()
        self._build_controls()
        self._show_question(animated=False)

    # ---------- ساختار UI ----------
    def _build_header(self):
        header = tk.Frame(self.root, bg=PALETTE["panel"], pady=8)
        header.pack(fill="x")
        title = tk.Label(header, text="تست شخصیت‌شناسی MBTI", font=("B Nazanin", 18, "bold"),
                         bg=PALETTE["panel"], fg=PALETTE["accent"])
        title.pack()

    def _build_progress(self):
        prog_frame = tk.Frame(self.root, bg=PALETTE["bg"])
        prog_frame.pack(pady=(12, 0))
        self.progress = ttk.Progressbar(prog_frame, orient="horizontal", length=460, mode="determinate")
        self.progress["maximum"] = len(self.questions)
        self.progress.pack()
        # استایل مینیمال برای ttk
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TProgressbar", thickness=10, troughcolor=PALETTE["panel"], background=PALETTE["muted"])

    def _build_question_area(self):
        area = tk.Frame(self.root, bg=PALETTE["bg"])
        area.pack(expand=True, fill="both")
        self.question_label = tk.Label(area, text="", font=("B Nazanin", 15), bg=PALETTE["bg"],
                                       fg=PALETTE["accent"], wraplength=480, justify="center")
        self.question_label.pack(expand=True, pady=10, padx=20)

    def _build_controls(self):
        ctrl = tk.Frame(self.root, bg=PALETTE["bg"])
        ctrl.pack(pady=6)

        # دکمه‌های بله/خیر — بزرگ و شاخص
        btn_frame = tk.Frame(ctrl, bg=PALETTE["bg"])
        btn_frame.pack(pady=(6, 0))

        self.yes_btn = tk.Button(btn_frame, text="✅ بله", font=("B Nazanin", 13, "bold"),
                                 width=14, height=1, bd=0,
                                 bg=PALETTE["yes"], fg=PALETTE["accent"],
                                 activebackground=PALETTE["yes"],
                                 command=lambda: self._on_answer("yes"))
        self.yes_btn.grid(row=0, column=0, padx=12)
        self._add_hover(self.yes_btn, hover_bg=self._shade(PALETTE["yes"], -0.06))

        self.no_btn = tk.Button(btn_frame, text="❌ خیر", font=("B Nazanin", 13, "bold"),
                                width=14, height=1, bd=0,
                                bg=PALETTE["no"], fg=PALETTE["accent"],
                                activebackground=PALETTE["no"],
                                command=lambda: self._on_answer("no"))
        self.no_btn.grid(row=0, column=1, padx=12)
        self._add_hover(self.no_btn, hover_bg=self._shade(PALETTE["no"], -0.06))

        # دکمه‌های کوچک قبلی/بعدی
        nav_frame = tk.Frame(ctrl, bg=PALETTE["bg"])
        nav_frame.pack(pady=(10, 0))

        self.back_btn = tk.Button(nav_frame, text="⬅ قبلی", font=("B Nazanin", 11),
                                  width=8, bd=0, bg=PALETTE["control"], fg=PALETTE["accent"],
                                  command=self._on_back)
        self.back_btn.grid(row=0, column=0, padx=8)
        self._add_hover(self.back_btn, hover_bg=self._shade(PALETTE["control"], -0.06))

        self.next_btn = tk.Button(nav_frame, text="بعدی ➡", font=("B Nazanin", 11),
                                  width=8, bd=0, bg=PALETTE["muted"], fg=PALETTE["accent"],
                                  command=self._on_next)
        self.next_btn.grid(row=0, column=1, padx=8)
        self._add_hover(self.next_btn, hover_bg=self._shade(PALETTE["muted"], -0.06))

        # ریست دکمه
        self.reset_btn = tk.Button(nav_frame, text="🔄 شروع دوباره", font=("B Nazanin", 10),
                                   width=12, bd=0, bg=PALETTE["panel"], fg=PALETTE["accent"],
                                   command=self._reset)
        self.reset_btn.grid(row=0, column=2, padx=10)
        self._add_hover(self.reset_btn, hover_bg=self._shade(PALETTE["panel"], -0.05))

    # ---------- helpers ----------
    def _add_hover(self, widget, hover_bg="#ddd"):
        def on_enter(e):
            widget._orig_bg = widget.cget("bg")
            widget.configure(bg=hover_bg)
        def on_leave(e):
            widget.configure(bg=getattr(widget, "_orig_bg", widget.cget("bg")))
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

    def _shade(self, hex_color, percent):
        """تغییر روشنایی رنگ (percent منفی تیره‌تر، مثبت روشن‌تر)"""
        hex_color = hex_color.lstrip("#")
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
        def clamp(v): return max(0, min(255, v))
        r = clamp(int(r + (255 - r) * percent)) if percent > 0 else clamp(int(r * (1 + percent)))
        g = clamp(int(g + (255 - g) * percent)) if percent > 0 else clamp(int(g * (1 + percent)))
        b = clamp(int(b + (255 - b) * percent)) if percent > 0 else clamp(int(b * (1 + percent)))
        return f"#{r:02x}{g:02x}{b:02x}"

    # ---------- منطق پاسخ‌دهی ----------
    def _on_answer(self, choice):
        """وقتی کاربر بله/خیر میزنه — ذخیره و انیمیشن به سوال بعدی"""
        # ذخیره پاسخ در آرایه (بازنویسی ممکن است اگر برگشته و تغییر داده)
        self.answers[self.index] = choice
        # مستقیم به بعدی با fade
        self._fade_to(lambda: self._advance_after_answer())

    def _advance_after_answer(self):
        # اگر هنوز سوالات باقی است به index بعدی برو
        if self.index < len(self.questions) - 1:
            self.index += 1
            self._show_question(animated=False)
        else:
            self._calculate_scores()
            self._show_result()

    def _on_back(self):
        """رفتن به سوال قبلی (بدون تغییر در answers مگر کاربر دوباره پاسخ دهد)"""
        if self.index > 0:
            self._fade_to(lambda: self._set_index(self.index - 1))

    def _on_next(self):
        """رفتن به سوال بعدی با شرط داشتن پاسخ"""
        # اجازه می‌دیم کاربر با next بره حتی اگر پاسخ نداده؛ اما اگر آخره و پاسخی نیست، از نمایش نتیجه جلوگیری کن
        if self.index < len(self.questions) - 1:
            self._fade_to(lambda: self._set_index(self.index + 1))
        else:
            # اگر انتهاست، فقط وقتی همه سوالات پاسخ داده شده‌اند نتیجه را نشان بده
            if any(a is None for a in self.answers):
                # اگر پاسخی نیست، برو به اولین سؤال بدون پاسخ
                first_none = self.answers.index(None) if None in self.answers else None
                if first_none is not None:
                    self._fade_to(lambda: self._set_index(first_none))
            else:
                self._calculate_scores()
                self._fade_to(self._show_result)

    def _set_index(self, new_index):
        self.index = new_index
        self._show_question(animated=False)

    # ---------- نمایش سوال/نتیجه ----------
    def _show_question(self, animated=True):
        q = self.questions[self.index]["text"]
        display_text = f"سؤال {self.index + 1} از {len(self.questions)}\n\n{q}"
        self.question_label.config(text=display_text)
        # تنظیم پروگرس
        self.progress["value"] = self.index
        # فعال/غیرفعال کردن دکمه قبلی
        if self.index == 0:
            self.back_btn.config(state="disabled")
        else:
            self.back_btn.config(state="normal")
        # تغییر متن next برای آخر یا معمولی
        if self.index == len(self.questions) - 1:
            self.next_btn.config(text="پایان")
        else:
            self.next_btn.config(text="بعدی ➡")
        # ظاهر کردن وضعیت بله/خیر (اگر قبلا جواب داده شده)
        cur_ans = self.answers[self.index]
        if cur_ans == "yes":
            self._mark_buttons(selected="yes")
        elif cur_ans == "no":
            self._mark_buttons(selected="no")
        else:
            self._mark_buttons(selected=None)

    def _mark_buttons(self, selected=None):
        # بازنشانی استایل پیش‌فرض
        self.yes_btn.configure(bg=PALETTE["yes"])
        self.no_btn.configure(bg=PALETTE["no"])
        if selected == "yes":
            self.yes_btn.configure(relief="sunken")
            self.no_btn.configure(relief="flat")
        elif selected == "no":
            self.no_btn.configure(relief="sunken")
            self.yes_btn.configure(relief="flat")
        else:
            self.yes_btn.configure(relief="flat")
            self.no_btn.configure(relief="flat")

    # ---------- انیمیشن fade (کل پنجره) ----------
    def _fade_to(self, on_complete):
        """انیمیشن محو شدن پنجره، انجام on_complete، سپس برگردوندن آلفا"""
        # fade out
        steps = FADE_STEPS
        def fade_out(step=0):
            alpha = 1.0 - (step / steps)
            self.root.wm_attributes("-alpha", alpha)
            if step < steps:
                self.root.after(STEP_DELAY, lambda: fade_out(step + 1))
            else:
                # اجرای کار پس از محو شدن کامل
                on_complete()
                # fade in
                fade_in()
        def fade_in(step=0):
            alpha = (step / steps)
            self.root.wm_attributes("-alpha", alpha)
            if step < steps:
                self.root.after(STEP_DELAY, lambda: fade_in(step + 1))
            else:
                # مطمئن شدن آلفا روی 1.0 هست
                self.root.wm_attributes("-alpha", 1.0)
        fade_out()

    # ---------- محاسبه امتیازها و درصدها ----------
    def _calculate_scores(self):
        self.scores = {"E":0,"I":0,"S":0,"N":0,"T":0,"F":0,"J":0,"P":0}
        for i, ans in enumerate(self.answers):
            if ans is None:
                continue
            dim = self.questions[i]["dimension"]
            if ans == "yes":
                if dim == "EI": self.scores["E"] += 1
                elif dim == "SN": self.scores["S"] += 1
                elif dim == "TF": self.scores["T"] += 1
                elif dim == "JP": self.scores["J"] += 1
            else:
                if dim == "EI": self.scores["I"] += 1
                elif dim == "SN": self.scores["N"] += 1
                elif dim == "TF": self.scores["F"] += 1
                elif dim == "JP": self.scores["P"] += 1

    def _percent(self, a, b):
        total = a + b if (a + b) > 0 else 1
        return round((a / total) * 100)

    def _show_result(self):
        # محاسبه نهایی اگر لازم
        if self.scores is None:
            self._calculate_scores()

        # ساختن تیپ نهایی
        result = (
            ("E" if self.scores["E"] >= self.scores["I"] else "I") +
            ("S" if self.scores["S"] >= self.scores["N"] else "N") +
            ("T" if self.scores["T"] >= self.scores["F"] else "F") +
            ("J" if self.scores["J"] >= self.scores["P"] else "P")
        )
        desc = DESCRIPTIONS.get(result, "توضیحی برای این تیپ یافت نشد.")

        # پاک کردن پنجره و نمایش نتیجه زیبا
        for w in self.root.winfo_children():
            w.destroy()

        # header ساده
        header = tk.Frame(self.root, bg=PALETTE["bg"], pady=8)
        header.pack(fill="x")
        tk.Label(header, text="نتیجه تست شما", font=("B Nazanin", 18, "bold"), bg=PALETTE["bg"], fg=PALETTE["accent"]).pack()

        # کارت نتیجه
        card = tk.Frame(self.root, bg=PALETTE["panel"], padx=18, pady=14)
        card.pack(pady=18, padx=18, fill="both", expand=True)

        tk.Label(card, text=result, font=("B Nazanin", 36, "bold"), bg=PALETTE["panel"], fg=PALETTE["accent"]).pack(pady=(2,6))
        tk.Label(card, text=desc, font=("B Nazanin", 13), bg=PALETTE["panel"], fg=PALETTE["accent"], wraplength=460, justify="center").pack(pady=(0,10))

        # درصدها
        e_pct = self._percent(self.scores["E"], self.scores["I"])
        s_pct = self._percent(self.scores["S"], self.scores["N"])
        t_pct = self._percent(self.scores["T"], self.scores["F"])
        j_pct = self._percent(self.scores["J"], self.scores["P"])

        pct_frame = tk.Frame(card, bg=PALETTE["panel"])
        pct_frame.pack(pady=6)

        tk.Label(pct_frame, text=f"E (برون‌گرایی): {e_pct}%  |  I: {100 - e_pct}%", font=("B Nazanin", 12), bg=PALETTE["panel"]).pack(pady=2)
        tk.Label(pct_frame, text=f"S (حسی): {s_pct}%  |  N: {100 - s_pct}%", font=("B Nazanin", 12), bg=PALETTE["panel"]).pack(pady=2)
        tk.Label(pct_frame, text=f"T (فکری): {t_pct}%  |  F: {100 - t_pct}%", font=("B Nazanin", 12), bg=PALETTE["panel"]).pack(pady=2)
        tk.Label(pct_frame, text=f"J (قضاوت‌گر): {j_pct}%  |  P: {100 - j_pct}%", font=("B Nazanin", 12), bg=PALETTE["panel"]).pack(pady=2)

        # دکمه‌های عملیاتی آخر
        ops = tk.Frame(self.root, bg=PALETTE["bg"])
        ops.pack(pady=10)
        tk.Button(ops, text="🔁 شروع دوباره", font=("B Nazanin", 12), width=14, bd=0,
                  bg=PALETTE["control"], fg=PALETTE["accent"], command=self._reset).grid(row=0, column=0, padx=8)
        tk.Button(ops, text="✖ بستن", font=("B Nazanin", 12), width=10, bd=0,
                  bg=PALETTE["panel"], fg=PALETTE["accent"], command=self.root.destroy).grid(row=0, column=1, padx=8)

    def _reset(self):
        # بازنشانی وضعیت
        self.answers = [None] * len(self.questions)
        self.index = 0
        self.scores = None
        # پاکسازی و بازسازی UI
        for w in self.root.winfo_children():
            w.destroy()
        self._build_header()
        self._build_progress()
        self._build_question_area()
        self._build_controls()
        self._show_question(animated=False)

# ------------------------------
# اجرای اپلیکیشن
# ------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = MBTITestApp(root)
    root.mainloop()