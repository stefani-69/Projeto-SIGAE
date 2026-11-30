# Tela 1: Visao Geral (KPIs, Proximo Atendimento e Fila Prioritaria)
from tkinter import messagebox
from motor1 import RISCOS

def render_visao(ui, w, h):
    x0, x1 = 252, w - 24
    ui.btn(x1 - 150, 72, "+ Cadastrar paciente", lambda: _nav(ui, "pacientes"), w=150)
    m = ui.motor
    med_ocup = sum(1 for x in m.idx_m.em_ordem() if x.situacao == "Em atendimento")
    kpis = [("Aguardando", m.fila.tamanho), ("Em atendimento", m.ativos.tamanho), ("Médicos livres", m.med_disp.tamanho), ("Ocupados", med_ocup)]
    cw = (x1 - x0 - 45) / 4
    for i, (t, v) in enumerate(kpis):
        cx = x0 + i * (cw + 15)
        ui.card(cx, 115, cx + cw, 200)
        ui.cv.create_text(cx + 14, 136, text=t, anchor="w", fill="#334155", font=("Segoe UI", 9, "bold"))
        ui.cv.create_text(cx + 14, 170, text=str(v), anchor="w", fill="#0F172A", font=("Segoe UI", 20, "bold"))

    ui.card(x0, 215, x1, 315)
    prox = m.fila.minimo()
    txt = f"Próximo: #{prox.id} {prox.nome} ({RISCOS[prox.risco]})" if prox else "Nenhum paciente na fila."
    ui.cv.create_text(x0 + 18, 245, text="Próximo atendimento", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    ui.cv.create_text(x0 + 18, 275, text=txt, anchor="w", fill="#1E3A5F", font=("Segoe UI", 10))
    ui.btn(x1 - 165, 250, "Chamar próximo", lambda: chamar_paciente(ui), w=150)

    ui.card(x0, 330, x1, h - 24)
    ui.cv.create_text(x0 + 18, 352, text="Fila prioritária", anchor="w", fill="#0F172A", font=("Segoe UI", 11, "bold"))
    y = 385
    for i, p in enumerate(m.fila.em_ordem()[:6], 1):
        ui.cv.create_text(x0 + 18, y, text=f"{i}º  #{p.id} {p.nome} — {RISCOS[p.risco]} (Chegada {p.chegada.strftime('%H:%M')})", anchor="w", fill="#0F172A", font=("Segoe UI", 9))
        y += 30

def _nav(ui, p): ui.pagina = p; ui.render()
def chamar_paciente(ui):
    try: p, m = ui.motor.chamar_proximo(); messagebox.showinfo("Chamada", f"{p.nome} -> {m.nome}"); ui.render()
    except Exception as e: messagebox.showwarning("Aviso", str(e))
