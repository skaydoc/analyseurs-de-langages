# Exercice 1 - Question 3
# Parser avec évaluation : g(x) = 3*x, f(x,y) = x+y, CONST = valeur entière
# Grammaire : E → CONST | MONA OUVR E FERM | DIA OUVR E COMMA E FERM

from sly import Parser
from fns import FonctionsLexer


class FonctionsParserEval(Parser):
    tokens = FonctionsLexer.tokens
    start = 'e'

    # e -> CONST : valeur de la constante (le lexer renvoie déjà un int)
    @_('CONST')
    def e(self, p):
        return p.CONST

    # e -> MONA OUVR e FERM : g(E) = 3 * E
    @_('MONA OUVR e FERM')
    def e(self, p):
        return 3 * p.e

    # e -> DIA OUVR e COMMA e FERM : f(E1, E2) = E1 + E2
    @_('DIA OUVR e COMMA e FERM')
    def e(self, p):
        return p.e0 + p.e1

