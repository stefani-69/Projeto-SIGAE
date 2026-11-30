# Modulo Motor 2: Operacoes de Medicos, Atendimentos e Carga de Teste (herda motor1)
from datetime import datetime, timedelta
from motor1 import BaseMotor, Medico, RISCOS

class MotorSIGAE(BaseMotor):
    def add_medico(self, nome, crm, sit="Disponível"):
        if not nome.strip() or not crm.strip(): raise ValueError("Preencha nome e CRM.")
        self.seq_m += 1
        m = Medico(self.seq_m, nome, crm, sit)
        self.idx_m.inserir(m.id, m)
        if sit == "Disponível": self.med_disp.inserir(m.k_eleg, m)
        return m

    def toggle_medico(self, mid):
        m = self.idx_m.buscar(mid)
        if not m or m.situacao == "Em atendimento": raise ValueError("Médico em consulta ativa.")
        if m.situacao == "Disponível":
            self.med_disp.remover(m.k_eleg); m.situacao = "Indisponível"
        else:
            m.situacao = "Disponível"; self.med_disp.inserir(m.k_eleg, m)

    def chamar_proximo(self):
        p, m = self.fila.minimo(), self.med_disp.minimo()
        if not p: raise ValueError("Fila de espera vazia.")
        if not m: raise ValueError("Nenhum médico disponível. Paciente permanece na fila.")
        self.fila.remover(p.k_prio); self.med_disp.remover(m.k_eleg); self.seq_a += 1
        p.situacao, p.medico, p.inicio = "Em atendimento", m.nome, datetime.now()
        m.situacao, m.ultima = "Em atendimento", self.seq_a
        self.ativos.inserir(p.id, p)
        return p, m

    def concluir(self, pid):
        p = self.ativos.buscar(pid)
        if not p: raise ValueError("Atendimento não encontrado.")
        self.ativos.remover(pid); p.situacao, p.conclusao = "Concluído", datetime.now()
        self._liberar_med(p.medico, inc=1)

    def desfazer(self, pid):
        p = self.ativos.buscar(pid)
        if not p: raise ValueError("Atendimento não encontrado.")
        self.ativos.remover(pid); self._liberar_med(p.medico)
        p.situacao, p.medico, p.inicio = "Aguardando", "Não atribuído", None
        self.fila.inserir(p.k_prio, p)

    def popular_teste(self):
        agora = datetime.now()
        if not self.idx_m.tamanho:
            for n, c in [("Dra. Camila Nunes", "CRM 40112"), ("Dr. Rafael Costa", "CRM 38904"), ("Dra. Fernanda Dias", "CRM 51209")]:
                self.add_medico(n, c)
        for nome, r, mins in [("Helena Rocha", 1, 8), ("Cauã Mendes", 4, 34), ("Beatriz Lima", 3, 14), ("Davi Nogueira", 2, 19), ("Valdir Campos", 5, 42)]:
            self.add_paciente(nome, r, agora - timedelta(minutes=mins))
