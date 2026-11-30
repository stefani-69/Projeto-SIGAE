# Modulo Motor 1: Modelos de dados e operacoes de Pacientes
from datetime import datetime
from arvore_rb import ArvoreRubroNegra
from arvore_avl import ArvoreAVL

RISCOS = {1: "1 - Emergência", 2: "2 - Muito urgente", 3: "3 - Urgente", 4: "4 - Pouco urgente", 5: "5 - Não urgente"}

class Paciente:
    def __init__(self, pid, nome, risco, dt):
        self.id, self.nome, self.risco, self.chegada = pid, nome.strip(), int(risco), dt
        self.situacao, self.medico, self.inicio, self.conclusao = "Aguardando", "Não atribuído", None, None
    @property
    def k_prio(self): return (self.risco, self.chegada.timestamp(), self.id)

class Medico:
    def __init__(self, mid, nome, crm, sit="Disponível"):
        self.id, self.nome, self.crm, self.situacao = mid, nome.strip(), crm.strip(), sit
        self.concluidas, self.ultima = 0, 0
    @property
    def k_eleg(self): return (self.concluidas, self.ultima, self.id)

class BaseMotor:
    def __init__(self): self.resetar()

    def resetar(self):
        self.seq_p = self.seq_m = self.seq_a = 0
        self.idx_p, self.fila, self.chegada_avl = ArvoreRubroNegra(), ArvoreRubroNegra(), ArvoreAVL()
        self.idx_m, self.med_disp, self.ativos = ArvoreRubroNegra(), ArvoreRubroNegra(), ArvoreRubroNegra()

    def _liberar_med(self, nome, inc=0):
        m = next((x for x in self.idx_m.em_ordem() if x.nome == nome), None)
        if m:
            m.concluidas += inc; m.situacao = "Disponível"
            self.med_disp.inserir(m.k_eleg, m)

    def add_paciente(self, nome, risco, dt=None):
        if not nome.strip(): raise ValueError("Informe o nome do paciente.")
        self.seq_p += 1
        p = Paciente(self.seq_p, nome, risco, dt or datetime.now())
        self.idx_p.inserir(p.id, p); self.fila.inserir(p.k_prio, p)
        self.chegada_avl.inserir((p.chegada.timestamp(), p.id), p)
        return p

    def reclassificar(self, pid, novo_risco):
        p = self.idx_p.buscar(pid)
        if not p or p.situacao != "Aguardando": raise ValueError("Paciente indisponível.")
        self.fila.remover(p.k_prio); p.risco = int(novo_risco); self.fila.inserir(p.k_prio, p)

    def cancelar(self, pid):
        p = self.idx_p.buscar(pid)
        if not p or p.situacao in ("Concluído", "Cancelado"): raise ValueError("Não é possível cancelar.")
        if p.situacao == "Aguardando": self.fila.remover(p.k_prio)
        elif p.situacao == "Em atendimento": self.ativos.remover(p.id); self._liberar_med(p.medico)
        p.situacao, p.conclusao = "Cancelado", datetime.now()
