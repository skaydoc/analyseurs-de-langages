# Évaluateur d'expressions booléennes
# Retourne la valeur booléenne (True/False) de l'expression
# Tous les identificateurs sont supposés valoir False

import ard
from ard import Ard


class ExoboolEval(Ard):
    """
    Analyseur avec action sémantique : évaluation d'expression booléenne.
    Chaque méthode de la grammaire retourne la valeur booléenne correspondante.
    Les identificateurs ont tous la valeur False.
    """

    def __init__(self):
        self._axiom = self._E

    def _E(self):
        """E → T E'  :  retourne la valeur de T combinée avec E' par ||"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            val = self._T()
            val = self._Ep(val)
            return val
        else:
            raise ard.SyntaxError("NO_RULE", "E", self._current)

    def _Ep(self, herite):
        """E' → || T E' | ε  :  attribut hérité = valeur accumulée à gauche"""
        if self._current.type in ('OR',):
            self._next()
            val = self._T()
            return self._Ep(herite or val)
        elif self._current.type in ('CLOSE_BRACKET', 'EOD'):
            return herite
        else:
            raise ard.SyntaxError("NO_RULE", "Ep", self._current)

    def _T(self):
        """T → F T'  :  retourne la valeur de F combinée avec T' par &&"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            val = self._F()
            val = self._Tp(val)
            return val
        else:
            raise ard.SyntaxError("NO_RULE", "T", self._current)

    def _Tp(self, herite):
        """T' → && F T' | ε  :  attribut hérité = valeur accumulée à gauche"""
        if self._current.type in ('AND',):
            self._next()
            val = self._F()
            return self._Tp(herite and val)
        elif self._current.type in ('OR', 'CLOSE_BRACKET', 'EOD'):
            return herite
        else:
            raise ard.SyntaxError("NO_RULE", "Tp", self._current)

    def _F(self):
        """F → ! F | ( E ) | CONSTANT | IDENT"""
        if self._current.type == 'CONSTANT':
            val = self._current.value  # True ou False (Python bool)
            self._next()
            return val
        elif self._current.type == 'IDENT':
            self._next()
            return False  # tout identificateur vaut False
        elif self._current.type == 'OPEN_BRACKET':
            self._next()
            val = self._E()
            self._eat('CLOSE_BRACKET')
            return val
        elif self._current.type == 'NOT':
            self._next()
            val = self._F()
            return not val
        else:
            raise ard.SyntaxError("NO_RULE", "F", self._current)


if __name__ == '__main__':
    parser = ExoboolEval()
    from exobool_lexer import ExoboolLexer
    lexer = ExoboolLexer()

    tests = [
        ("true", True),
        ("false", False),
        ("!false", True),
        ("!true", False),
        ("true && true", True),
        ("true && false", False),
        ("true || false", True),
        ("false || false", False),
        ("a && b", False),
        ("a || true", True),
        ("!(false || false)", True),
        ("true && !false", True),
    ]

    print("=== Évaluateur d'expressions ===")
    for text, attendu in tests:
        resultat = parser.parse(text, lexer)
        status = "OK" if resultat == attendu else f"ÉCHEC (obtenu {resultat}, attendu {attendu})"
        print(f"  {text:30s} -> {resultat!s:6s} {status}")
