# Tela 5: Historico (Atendimentos Concluidos e Cancelados com Busca)
import tkinter as tk

def render_historico(ui, w, h):
    x0, x1 = 252, w - 24
    ui.card(x0, 75, x1, h - 24)
    ui.cv.create_text(x0 + 18, 96, text="Histórico de atendimentos (Concluídos e Cancelados)", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    ui.cv.create_window(x1 - 220, 88, window=tk.Entry(ui.cv, textvariable=ui.v_h_busca, font=("Segoe UI", 9)), anchor="nw", width=200, height=26)
    ui.btn(x1 - 295, 88, "Buscar", ui.render, w=68)
    q = ui.v_h_busca.get().strip().lower()
    y = 135
    for p in [x for x in ui.motor.chegada_avl.em_ordem() if x.situacao in ("Concluído", "Cancelado")]:
        if q and q not in p.nome.lower() and q != str(p.id): continue
        ui.cv.create_text(x0 + 18, y, text=f"#{p.id}  {p.nome}  |  Médico: {p.medico}  |  {p.situacao}", anchor="w", fill="#0F172A", font=("Segoe UI", 9))
        y += 30
