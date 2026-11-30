# Tela 4: Medicos (Cadastro e Equipe Medica)
import tkinter as tk
from tkinter import ttk, messagebox

def render_medicos(ui, w, h):
    x0, x1 = 252, w - 24
    ui.card(x0, 75, x1, 240)
    ui.cv.create_text(x0 + 18, 96, text="Novo médico", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    ui.cv.create_window(x0 + 18, 120, window=tk.Entry(ui.cv, textvariable=ui.v_m_nome, font=("Segoe UI", 10)), anchor="nw", width=280, height=30)
    ui.cv.create_window(x0 + 310, 120, window=tk.Entry(ui.cv, textvariable=ui.v_m_crm, font=("Segoe UI", 10)), anchor="nw", width=160, height=30)
    cb = ttk.Combobox(ui.cv, textvariable=ui.v_m_sit, values=["Disponível", "Indisponível"], state="readonly", font=("Segoe UI", 10))
    ui.cv.create_window(x0 + 485, 120, window=cb, anchor="nw", width=150, height=30)
    ui.btn(x0 + 18, 168, "Cadastrar médico", lambda: _cad_med(ui), w=145)

    ui.card(x0, 255, x1, h - 24)
    ui.cv.create_text(x0 + 18, 276, text="Equipe médica", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    y = 310
    for m in ui.motor.idx_m.em_ordem()[:8]:
        ui.cv.create_text(x0 + 18, y, text=f"#{m.id}  {m.nome} ({m.crm})  |  Concluídas: {m.concluidas}  |  {m.situacao}", anchor="w", fill="#0F172A", font=("Segoe UI", 9))
        if m.situacao != "Em atendimento":
            ui.link(x1 - 135, y, "Alternar status", lambda mid=m.id: _tog_med(ui, mid))
        y += 32

def _cad_med(ui):
    try: ui.motor.add_medico(ui.v_m_nome.get(), ui.v_m_crm.get(), ui.v_m_sit.get()); ui.v_m_nome.set(""); ui.v_m_crm.set(""); ui.render()
    except Exception as e: messagebox.showwarning("Validação", str(e))
def _tog_med(ui, mid):
    try: ui.motor.toggle_medico(mid); ui.render()
    except Exception as e: messagebox.showwarning("Aviso", str(e))
