# Exercice 1 - Question 1
# Parser pour le langage des fonctions f, g, c (sans action sémantique)
# Grammaire : E → CONST | MONA OUVR E FERM | DIA OUVR E COMMA E FERM

from sly import Parser
from fns import FonctionsLexer


class FonctionsParser(Parser):
    tokens = FonctionsLexer.tokens
    start = 'e'

    # e -> CONST
    @_('CONST')
    def e(self, p):
        return None

    # e -> MONA OUVR e FERM     (g(E))
    @_('MONA OUVR e FERM')
    def e(self, p):
        return None

    # e -> DIA OUVR e COMMA e FERM    (f(E, E))
    @_('DIA OUVR e COMMA e FERM')
    def e(self, p):
        return None

