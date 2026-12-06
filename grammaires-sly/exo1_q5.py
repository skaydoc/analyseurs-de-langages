# Exercice 1 - Question 5
# Parser combiné : attribut = triplet (nb_constantes, valeur, profondeur)
# Grammaire : E → CONST | MONA OUVR E FERM | DIA OUVR E COMMA E FERM

from sly import Parser
from fns import FonctionsLexer


class FonctionsParserCombined(Parser):
    tokens = FonctionsLexer.tokens
    start = 'e'

    # e -> CONST : (1 constante, valeur, profondeur 0)
    @_('CONST')
    def e(self, p):
        return (1, p.CONST, 0)

    # e -> MONA OUVR e FERM : g(E)
    #   nb_const = E.nb_const
    #   valeur   = 3 * E.valeur
    #   prof     = 1 + E.prof
    @_('MONA OUVR e FERM')
    def e(self, p):
        nb, val, depth = p.e
        return (nb, 3 * val, 1 + depth)

    # e -> DIA OUVR e COMMA e FERM : f(E1, E2)
    #   nb_const = E1.nb_const + E2.nb_const
    #   valeur   = E1.valeur + E2.valeur
    #   prof     = 1 + max(E1.prof, E2.prof)
    @_('DIA OUVR e COMMA e FERM')
    def e(self, p):
        nb1, val1, depth1 = p.e0
        nb2, val2, depth2 = p.e1
        return (nb1 + nb2, val1 + val2, 1 + max(depth1, depth2))

