# Exercice 2 - Question 2
# Parser pour expressions booléennes avec évaluation (attributs synthétisés)
# Grammaire :
#   E → E OR T | T
#   T → T AND F | F
#   F → NOT F | OUVR E FERM | CONSTANT | IDENT
#
# Sémantique :
#   - CONSTANT : sa valeur (True/False, déjà convertie par le lexer)
#   - IDENT : tous les identifiants valent False
#   - OR : disjonction logique
#   - AND : conjonction logique
#   - NOT : négation logique

from sly import Parser
from bool_lexer import BoolLexer


class BoolParserEval(Parser):
    tokens = BoolLexer.tokens
    start = 'e'

    # e -> e OR t
    @_('e OR t')
    def e(self, p):
        return p.e or p.t

    # e -> t
    @_('t')
    def e(self, p):
        return p.t

    # t -> t AND f
    @_('t AND f')
    def t(self, p):
        return p.t and p.f

    # t -> f
    @_('f')
    def t(self, p):
        return p.f

    # f -> NOT f
    @_('NOT f')
    def f(self, p):
        return not p.f

    # f -> OUVR e FERM
    @_('OUVR e FERM')
    def f(self, p):
        return p.e

    # f -> CONSTANT
    @_('CONSTANT')
    def f(self, p):
        return p.CONSTANT

    # f -> IDENT (tous les identifiants valent False)
    @_('IDENT')
    def f(self, p):
        return False

