# Estrutura 2: Arvore AVL (Ordenacao cronologica de chegada e historico)
class NoAVL:
    def __init__(self, chave, valor):
        self.chave, self.valor, self.altura = chave, valor, 1
        self.esq = self.dir = None

class ArvoreAVL:
    def __init__(self):
        self.raiz, self.tamanho = None, 0

    def _h(self, n):
        return n.altura if n else 0

    def _rot_dir(self, y):
        x = y.esq; y.esq = x.dir; x.dir = y
        y.altura = 1 + max(self._h(y.esq), self._h(y.dir))
        x.altura = 1 + max(self._h(x.esq), self._h(x.dir))
        return x

    def _rot_esq(self, x):
        y = x.dir; x.dir = y.esq; y.esq = x
        x.altura = 1 + max(self._h(x.esq), self._h(x.dir))
        y.altura = 1 + max(self._h(y.esq), self._h(y.dir))
        return y

    def inserir(self, chave, valor):
        def ins(n):
            if not n:
                self.tamanho += 1
                return NoAVL(chave, valor)
            if chave < n.chave: n.esq = ins(n.esq)
            elif chave > n.chave: n.dir = ins(n.dir)
            else:
                n.valor = valor
                return n
            n.altura = 1 + max(self._h(n.esq), self._h(n.dir))
            fb = self._h(n.dir) - self._h(n.esq)
            if fb < -1 and chave < n.esq.chave: return self._rot_dir(n)
            if fb > 1 and chave > n.dir.chave: return self._rot_esq(n)
            if fb < -1 and chave > n.esq.chave:
                n.esq = self._rot_esq(n.esq); return self._rot_dir(n)
            if fb > 1 and chave < n.dir.chave:
                n.dir = self._rot_dir(n.dir); return self._rot_esq(n)
            return n
        self.raiz = ins(self.raiz)

    def em_ordem(self):
        out = []
        def dfs(n):
            if n: dfs(n.esq); out.append(n.valor); dfs(n.dir)
        dfs(self.raiz)
        return out
