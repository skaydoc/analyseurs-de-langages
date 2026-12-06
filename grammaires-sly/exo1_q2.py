# Exercice 1 - Question 2
# Parser avec attribut synthétisé : nombre de constantes dans l'expression
# Grammaire : E → CONST | MONA OUVR E FERM | DIA OUVR E COMMA E FERM

from sly import Parser
from fns import FonctionsLexer


class FonctionsParserNbConst(Parser):
    tokens = FonctionsLexer.tokens
    start = 'e'

    # e -> CONST : une constante => 1
    @_('CONST')
    def e(self, p):
        return 1

    # e -> MONA OUVR e FERM : g(E) => même nombre que E
    @_('MONA OUVR e FERM')
    def e(self, p):
        return p.e

    # e -> DIA OUVR e COMMA e FERM : f(E, E) => somme des deux sous-expressions
    @_('DIA OUVR e COMMA e FERM')
    def e(self, p):
        return p.e0 + p.e1

