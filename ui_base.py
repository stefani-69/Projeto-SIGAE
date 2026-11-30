# Base grafica sem Frame: Degrade azul, Glassmorphism e Hover na barra esquerda
import tkinter as tk
from datetime import datetime

class BaseCanvasUI:
    def __init__(self, root, motor):
        self.root, self.motor = root, motor
        self.pagina, self.hover, self.hitboxes = "visao", None, {}
        self.cv = tk.Canvas(root, highlightthickness=0, bd=0)
        self.cv.pack(fill="both", expand=True)
        self.cv.bind("<Configure>", lambda e: self.render())
        self.cv.bind("<Motion>", self._on_move)
        self.cv.bind("<Button-1>", self._on_click)

    def _on_move(self, e):
        h = next((k for k, (x1, y1, x2, y2) in self.hitboxes.items() if x1 <= e.x <= x2 and y1 <= e.y <= y2), None)
        if h != self.hover:
            self.hover = h
            self.desenhar_menu(max(self.cv.winfo_height(), 720))

    def _on_click(self, e):
        for k, (x1, y1, x2, y2) in self.hitboxes.items():
            if x1 <= e.x <= x2 and y1 <= e.y <= y2 and self.pagina != k:
                self.pagina = k; self.render(); break

    def card(self, x1, y1, x2, y2, fill="#EAF5FC", out="#FFFFFF", tags=""):
        pts = [x1+14,y1, x2-14,y1, x2,y1, x2,y1+14, x2,y2-14, x2,y2, x2-14,y2, x1+14,y2, x1,y2, x1,y2-14, x1,y1+14, x1,y1]
        return self.cv.create_polygon(pts, smooth=True, fill=fill, outline=out, width=1.5, tags=tags)

    def btn(self, x, y, txt, cmd, bg="#1565C0", fg="#FFFFFF", w=None):
        b = tk.Button(self.cv, text=txt, command=cmd, bg=bg, fg=fg, relief="flat", bd=0, font=("Segoe UI", 9, "bold"), cursor="hand2", padx=10, pady=4)
        self.cv.create_window(x, y, window=b, anchor="nw", width=w) if w else self.cv.create_window(x, y, window=b, anchor="nw")

    def link(self, x, y, txt, cmd, fg="#1565C0"):
        l = tk.Label(self.cv, text=txt, bg="#EAF5FC", fg=fg, font=("Segoe UI", 9, "bold"), cursor="hand2")
        l.bind("<Button-1>", lambda e: cmd())
        self.cv.create_window(x, y, window=l, anchor="w")

    def degrade(self, w, h):
        for i in range(0, h, 4):
            t = i / max(1, h)
            cor = f"#{int(205+(79-205)*t):02x}{int(234+(148-234)*t):02x}{int(249+(212-249)*t):02x}"
            self.cv.create_rectangle(0, i, w, i + 4, fill=cor, outline="")

    def desenhar_menu(self, h):
        self.cv.delete("menu")
        self.hitboxes.clear()
        self.card(14, 14, 226, h - 14, fill="#EBF6FD", tags="menu")
        self.cv.create_text(34, 42, text="+ SIGAE", anchor="w", fill="#0D47A1", font=("Segoe UI", 14, "bold"), tags="menu")
        itens = [("visao", "Visão geral"), ("pacientes", "Pacientes"), ("atendimentos", "Atendimentos"), ("medicos", "Médicos"), ("historico", "Histórico")]
        y = 90
        for k, rot in itens:
            self.hitboxes[k] = (24, y, 216, y + 38)
            if self.hover == k:  # Retangulo azul claro SO aparece no hover do mouse
                self.card(24, y, 216, y + 38, fill="#CBE7FA", out="#90CAF9", tags="menu")
            f = ("Segoe UI", 10, "bold") if self.pagina == k else ("Segoe UI", 10)
            self.cv.create_text(38, y + 19, text=rot, anchor="w", fill="#0F172A", font=f, tags="menu")
            y += 46

    def cabecalho(self, w, titulo):
        self.cv.create_text(252, 36, text=titulo, anchor="w", fill="#0F172A", font=("Segoe UI", 18, "bold"))
        dt = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.cv.create_text(w - 24, 36, text=f"● Sistema ativo   {dt}", anchor="e", fill="#1E3A5F", font=("Segoe UI", 9, "bold"))
