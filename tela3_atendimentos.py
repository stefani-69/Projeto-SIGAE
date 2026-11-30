# Tela 3: Atendimentos (Fila de Espera e Consultas em Andamento)
from tkinter import messagebox
from motor1 import RISCOS
from tela1_visao import chamar_paciente
from tela2_pacientes import reclassificar_pac, cancelar_pac

def render_atendimentos(ui, w, h):
    x0, x1 = 252, w - 24
    ui.card(x0, 75, x1, 140)
    ui.cv.create_text(x0 + 18, 108, text="Fila de espera prioritária e consultas em andamento", anchor="w", fill="#0F172A", font=("Segoe UI", 10, "bold"))
    ui.btn(x1 - 190, 90, "Chamar próximo paciente", lambda: chamar_paciente(ui), w=175)

    ui.card(x0, 155, x1, 410)
    ui.cv.create_text(x0 + 18, 176, text="Fila de espera", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    y = 210
    for i, p in enumerate(ui.motor.fila.em_ordem()[:5], 1):
        ui.cv.create_text(x0 + 18, y, text=f"{i}º  #{p.id} {p.nome}  |  {RISCOS[p.risco]}  |  {p.chegada.strftime('%H:%M')}", anchor="w", fill="#0F172A", font=("Segoe UI", 9))
        ui.link(x1 - 190, y, "Alterar urgência", lambda pid=p.id: reclassificar_pac(ui, pid))
        ui.link(x1 - 75, y, "Cancelar", lambda pid=p.id: cancelar_pac(ui, pid), fg="#DC2626")
        y += 32

    ui.card(x0, 425, x1, h - 24)
    ui.cv.create_text(x0 + 18, 446, text="Em atendimento", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    y = 480
    for p in ui.motor.ativos.em_ordem()[:5]:
        ui.cv.create_text(x0 + 18, y, text=f"#{p.id} {p.nome}  |  Médico: {p.medico}  |  {RISCOS[p.risco]}", anchor="w", fill="#0F172A", font=("Segoe UI", 9))
        ui.link(x1 - 195, y, "Concluir", lambda pid=p.id: _concluir(ui, pid), fg="#16A34A")
        ui.link(x1 - 130, y, "Desfazer", lambda pid=p.id: _desfazer(ui, pid), fg="#D97706")
        ui.link(x1 - 65, y, "Cancelar", lambda pid=p.id: cancelar_pac(ui, pid), fg="#DC2626")
        y += 32

def _concluir(ui, pid):
    if messagebox.askyesno("Confirmar", "Concluir consulta?"): ui.motor.concluir(pid); ui.render()
def _desfazer(ui, pid):
    if messagebox.askyesno("Confirmar", "Desfazer chamada?"): ui.motor.desfazer(pid); ui.render()
