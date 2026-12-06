# Exercice 2 - Question 1
# Parser pour expressions booléennes (sans action sémantique)
# Grammaire (avec récursivité gauche, OK pour LALR) :
#   E → E OR T | T
#   T → T AND F | F
#   F → NOT F | OUVR E FERM | CONSTANT | IDENT

from sly import Parser
from bool_lexer import BoolLexer


class BoolParser(Parser):
    tokens = BoolLexer.tokens
    start = 'e'

    # e -> e OR t
    @_('e OR t')
    def e(self, p):
        return None

    # e -> t
    @_('t')
    def e(self, p):
        return None

    # t -> t AND f
    @_('t AND f')
    def t(self, p):
        return None

    # t -> f
    @_('f')
    def t(self, p):
        return None

    # f -> NOT f
    @_('NOT f')
    def f(self, p):
        return None

    # f -> OUVR e FERM
    @_('OUVR e FERM')
    def f(self, p):
        return None

    # f -> CONSTANT
    @_('CONSTANT')
    def f(self, p):
        return None

    # f -> IDENT
    @_('IDENT')
    def f(self, p):
        return None

