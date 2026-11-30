# Estrutura 1: Arvore Rubro-Negra (Indexacao e Fila Prioritaria)
RED, BLACK = 0, 1

class NoRB:
    def __init__(self, chave, valor):
        self.chave, self.valor, self.cor = chave, valor, RED
        self.esq = self.dir = self.pai = None

class ArvoreRubroNegra:
    def __init__(self):
        self.NIL = NoRB(None, None)
        self.NIL.cor = BLACK
        self.raiz = self.NIL
        self.tamanho = 0

    def buscar(self, chave):
        a = self.raiz
        while a != self.NIL:
            if chave == a.chave: return a.valor
            a = a.esq if chave < a.chave else a.dir
        return None

    def minimo(self):
        if self.raiz == self.NIL: return None
        a = self.raiz
        while a.esq != self.NIL: a = a.esq
        return a.valor

    def _rot_esq(self, x):
        y = x.dir; x.dir = y.esq
        if y.esq != self.NIL: y.esq.pai = x
        y.pai = x.pai
        if not x.pai: self.raiz = y
        elif x == x.pai.esq: x.pai.esq = y
        else: x.pai.dir = y
        y.esq = x; x.pai = y

    def _rot_dir(self, y):
        x = y.esq; y.esq = x.dir
        if x.dir != self.NIL: x.dir.pai = y
        x.pai = y.pai
        if not y.pai: self.raiz = x
        elif y == y.pai.dir: y.pai.dir = x
        else: y.pai.esq = x
        x.dir = y; y.pai = x

    def inserir(self, chave, valor):
        n = NoRB(chave, valor); n.esq = n.dir = self.NIL
        p, a = None, self.raiz
        while a != self.NIL:
            p = a
            if chave == a.chave: a.valor = valor; return
            a = a.esq if chave < a.chave else a.dir
        n.pai = p
        if not p: self.raiz = n
        elif chave < p.chave: p.esq = n
        else: p.dir = n
        self.tamanho += 1
        while n.pai and n.pai.cor == RED:
            avo = n.pai.pai
            if not avo: break
            esq = (n.pai == avo.esq)
            tio = avo.dir if esq else avo.esq
            if tio.cor == RED:
                n.pai.cor = tio.cor = BLACK; avo.cor = RED; n = avo
            else:
                if (esq and n == n.pai.dir) or (not esq and n == n.pai.esq):
                    n = n.pai; (self._rot_esq if esq else self._rot_dir)(n)
                n.pai.cor = BLACK; avo.cor = RED
                (self._rot_dir if esq else self._rot_esq)(avo)
        self.raiz.cor = BLACK

    def remover(self, chave):
        items = [(x.chave, x.valor) for x in self._nos() if x.chave != chave]
        if len(items) == self.tamanho: return False
        self.__init__()
        for k, v in items: self.inserir(k, v)
        return True

    def _nos(self):
        out = []
        def dfs(x):
            if x != self.NIL: dfs(x.esq); out.append(x); dfs(x.dir)
        dfs(self.raiz)
        return out

    def em_ordem(self):
        return [x.valor for x in self._nos()]
