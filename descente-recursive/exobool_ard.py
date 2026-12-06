# Analyseur syntaxique LL(1) pour les expressions booléennes
# Grammaire :
#   E  → T E'
#   E' → || T E' | ε
#   T  → F T'
#   T' → && F T' | ε
#   F  → ! F | ( E ) | CONSTANT | IDENT

import ard
from ard import Ard


class ExoboolArd(Ard):
    """
    Analyseur syntaxique LL(1) simple (sans actions sémantiques)
    pour les expressions booléennes à la Java.
    Vérifie que l'expression est syntaxiquement correcte.
    """

    def __init__(self):
        self._axiom = self._E

    def _E(self):
        """E → T E'"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            self._T()
            self._Ep()
        else:
            raise ard.SyntaxError("NO_RULE", "E", self._current)

    def _Ep(self):
        """E' → || T E' | ε"""
        if self._current.type in ('OR',):
            self._next()
            self._T()
            self._Ep()
        elif self._current.type in ('CLOSE_BRACKET', 'EOD'):
            return
        else:
            raise ard.SyntaxError("NO_RULE", "Ep", self._current)

    def _T(self):
        """T → F T'"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            self._F()
            self._Tp()
        else:
            raise ard.SyntaxError("NO_RULE", "T", self._current)

    def _Tp(self):
        """T' → && F T' | ε"""
        if self._current.type in ('AND',):
            self._next()
            self._F()
            self._Tp()
        elif self._current.type in ('OR', 'CLOSE_BRACKET', 'EOD'):
            return
        else:
            raise ard.SyntaxError("NO_RULE", "Tp", self._current)

    def _F(self):
        """F → ! F | ( E ) | CONSTANT | IDENT"""
        if self._current.type in ('CONSTANT', 'IDENT'):
            self._next()
        elif self._current.type in ('OPEN_BRACKET',):
            self._next()
            self._E()
            self._eat('CLOSE_BRACKET')
        elif self._current.type in ('NOT',):
            self._next()
            self._F()
        else:
            raise ard.SyntaxError("NO_RULE", "F", self._current)


if __name__ == '__main__':
    parser = ExoboolArd()
    from exobool_lexer import ExoboolLexer
    lexer = ExoboolLexer()

    tests_valides = ["a && b", "true || false", "!a && (b || c)",
                     "a && b && (TRUE || a || c)", "(a || b) && (c || d)"]
    tests_invalides = ["a &&", "&& b", "(a || b"]

    print("=== Analyseur syntaxique ===")
    for text in tests_valides:
        try:
            parser.parse(text, lexer)
            print(f"  {text:40s} -> Accepté (OK)")
        except ard.SyntaxError as e:
            print(f"  {text:40s} -> ERREUR INATTENDUE: {e}")

    for text in tests_invalides:
        try:
            parser.parse(text, lexer)
            print(f"  {text:40s} -> AURAIT DÛ ÉCHOUER")
        except (ard.SyntaxError, ard.ParserException):
            print(f"  {text:40s} -> Rejeté (OK)")