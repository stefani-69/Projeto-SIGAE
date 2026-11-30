# Tela 2: Pacientes (Cadastro, Listagem AVL, Alterar Urgencia e Cancelar)
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from motor1 import RISCOS

def render_pacientes(ui, w, h):
    x0, x1 = 252, w - 24
    ui.card(x0, 75, x1, 250)
    ui.cv.create_text(x0 + 18, 96, text="Novo paciente", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    ui.cv.create_window(x0 + 18, 120, window=tk.Entry(ui.cv, textvariable=ui.v_p_nome, font=("Segoe UI", 10)), anchor="nw", width=360, height=30)
    cb = ttk.Combobox(ui.cv, textvariable=ui.v_p_risco, values=list(RISCOS.values()), state="readonly", font=("Segoe UI", 10))
    ui.cv.create_window(x0 + 395, 120, window=cb, anchor="nw", width=220, height=30)
    ui.btn(x0 + 18, 168, "Cadastrar paciente", lambda: _cad_pac(ui), w=150)
    ui.btn(x0 + 180, 168, "Limpar campos", lambda: (ui.v_p_nome.set(""), ui.v_p_risco.set("3 - Urgente")), bg="#CBD5E1", fg="#0F172A", w=120)

    ui.card(x0, 265, x1, h - 24)
    ui.cv.create_text(x0 + 18, 286, text="Pacientes cadastrados", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    y = 320
    for p in ui.motor.chegada_avl.em_ordem()[:8]:
        ui.cv.create_text(x0 + 18, y, text=f"#{p.id}  {p.nome}  |  {RISCOS[p.risco]}  |  {p.situacao}", anchor="w", fill="#0F172A", font=("Segoe UI", 9))
        if p.situacao == "Aguardando":
            ui.link(x1 - 190, y, "Alterar urgência", lambda pid=p.id: reclassificar_pac(ui, pid))
            ui.link(x1 - 75, y, "Cancelar", lambda pid=p.id: cancelar_pac(ui, pid), fg="#DC2626")
        y += 32

def _cad_pac(ui):
    try:
        r = int(ui.v_p_risco.get().split("-")[0].strip())
        ui.motor.add_paciente(ui.v_p_nome.get(), r); ui.v_p_nome.set(""); ui.render()
    except Exception as e: messagebox.showwarning("Validação", str(e))

def reclassificar_pac(ui, pid):
    n = simpledialog.askinteger("Urgência", "Novo nível (1 a 5):", minvalue=1, maxvalue=5)
    if n: ui.motor.reclassificar(pid, n); ui.render()

def cancelar_pac(ui, pid):
    if messagebox.askyesno("Confirmar", "Cancelar atendimento?"): ui.motor.cancelar(pid); ui.render()
