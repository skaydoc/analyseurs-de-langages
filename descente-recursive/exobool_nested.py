# Profondeur maximale d'imbrication de parenthèses
# Exemples :
#   a && b && (TRUE || a || c)       → 1
#   a && b && TRUE || a || c         → 0
#   ( a && b ) || (a && (b || c))    → 2

import ard
from ard import Ard


class ExoboolNested(Ard):
    """
    Analyseur avec action sémantique : calcul du niveau maximal d'imbrication de parenthèses.
    Chaque méthode retourne la profondeur maximale de parenthèses dans la sous-expression.
    """

    def __init__(self):
        self._axiom = self._E

    def _E(self):
        """E → T E'  :  max des profondeurs de T et E'"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            depth = self._T()
            depth = max(depth, self._Ep())
            return depth
        else:
            raise ard.SyntaxError("NO_RULE", "E", self._current)

    def _Ep(self):
        """E' → || T E' | ε"""
        if self._current.type in ('OR',):
            self._next()
            depth = self._T()
            depth = max(depth, self._Ep())
            return depth
        elif self._current.type in ('CLOSE_BRACKET', 'EOD'):
            return 0
        else:
            raise ard.SyntaxError("NO_RULE", "Ep", self._current)

    def _T(self):
        """T → F T'  :  max des profondeurs de F et T'"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            depth = self._F()
            depth = max(depth, self._Tp())
            return depth
        else:
            raise ard.SyntaxError("NO_RULE", "T", self._current)

    def _Tp(self):
        """T' → && F T' | ε"""
        if self._current.type in ('AND',):
            self._next()
            depth = self._F()
            depth = max(depth, self._Tp())
            return depth
        elif self._current.type in ('OR', 'CLOSE_BRACKET', 'EOD'):
            return 0
        else:
            raise ard.SyntaxError("NO_RULE", "Tp", self._current)

    def _F(self):
        """F → ! F | ( E ) | CONSTANT | IDENT"""
        if self._current.type == 'CONSTANT':
            self._next()
            return 0
        elif self._current.type == 'IDENT':
            self._next()
            return 0
        elif self._current.type == 'OPEN_BRACKET':
            self._next()
            depth = self._E()
            self._eat('CLOSE_BRACKET')
            return 1 + depth  # on ajoute 1 pour ce niveau de parenthèses
        elif self._current.type == 'NOT':
            self._next()
            return self._F()
        else:
            raise ard.SyntaxError("NO_RULE", "F", self._current)


if __name__ == '__main__':
    parser = ExoboolNested()
    from exobool_lexer import ExoboolLexer
    lexer = ExoboolLexer()

    tests = [
        ("a && b && (TRUE || a || c)", 1),
        ("a && b && TRUE || a || c", 0),
        ("( a && b ) || (a && (b || c))", 2),
        ("((( a )))", 3),
        ("a", 0),
    ]

    print("=== Profondeur d'imbrication ===")
    for text, attendu in tests:
        resultat = parser.parse(text, lexer)
        status = "OK" if resultat == attendu else f"ÉCHEC (obtenu {resultat}, attendu {attendu})"
        print(f"  {text:40s} -> {resultat}  {status}")
