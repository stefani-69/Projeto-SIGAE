# Ponto de entrada: interliga motor2, ui_base e as 5 telas individuais
import tkinter as tk
from tkinter import messagebox
from motor2 import MotorSIGAE
from ui_base import BaseCanvasUI
from tela1_visao import render_visao
from tela2_pacientes import render_pacientes
from tela3_atendimentos import render_atendimentos
from tela4_medicos import render_medicos
from tela5_historico import render_historico

class SIGAEApp(BaseCanvasUI):
    def __init__(self, root):
        super().__init__(root, MotorSIGAE())
        self.v_p_nome, self.v_p_risco = tk.StringVar(), tk.StringVar(value="3 - Urgente")
        self.v_m_nome, self.v_m_crm, self.v_m_sit = tk.StringVar(), tk.StringVar(), tk.StringVar(value="Disponível")
        self.v_h_busca = tk.StringVar()
        self.render()

    def render(self):
        w, h = max(self.cv.winfo_width(), 1180), max(self.cv.winfo_height(), 720)
        for c in self.cv.winfo_children(): c.destroy()
        self.cv.delete("all")
        self.degrade(w, h)
        self.desenhar_menu(h)
        self.btn(28, h - 85, "Popular teste", lambda: (self.motor.popular_teste(), self.render()), w=88)
        self.btn(122, h - 85, "Limpar", self._limpar, bg="#CBD5E1", fg="#0F172A", w=88)

        titulos = {"visao": "Visão geral", "pacientes": "Pacientes", "atendimentos": "Atendimentos", "medicos": "Médicos", "historico": "Histórico"}
        self.cabecalho(w, titulos[self.pagina])
        rotas = {"visao": render_visao, "pacientes": render_pacientes, "atendimentos": render_atendimentos, "medicos": render_medicos, "historico": render_historico}
        rotas[self.pagina](self, w, h)

    def _limpar(self):
        if messagebox.askyesno("Limpar", "Apagar todos os registros?"):
            self.motor.resetar(); self.render()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("SIGAE | Sistema de Gerenciamento de Atendimentos")
    root.geometry("1280x760")
    SIGAEApp(root)
    root.mainloop()
