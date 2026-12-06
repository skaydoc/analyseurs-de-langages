# Exercice 1 - Question 4
# Parser avec calcul du nombre maximal de niveaux d'imbrication
# c => 0, g(E) => 1 + depth(E), f(E1, E2) => 1 + max(depth(E1), depth(E2))
# Grammaire : E → CONST | MONA OUVR E FERM | DIA OUVR E COMMA E FERM

from sly import Parser
from fns import FonctionsLexer


class FonctionsParserDepth(Parser):
    tokens = FonctionsLexer.tokens
    start = 'e'

    # e -> CONST : profondeur 0 (pas d'appel de fonction)
    @_('CONST')
    def e(self, p):
        return 0

    # e -> MONA OUVR e FERM : g(E) => 1 niveau + profondeur de E
    @_('MONA OUVR e FERM')
    def e(self, p):
        return 1 + p.e

    # e -> DIA OUVR e COMMA e FERM : f(E1, E2) => 1 + max des deux
    @_('DIA OUVR e COMMA e FERM')
    def e(self, p):
        return 1 + max(p.e0, p.e1)

