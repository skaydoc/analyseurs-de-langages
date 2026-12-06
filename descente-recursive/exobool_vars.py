# Compteur de variables : retourne le nombre d'occurrences d'identificateurs
# Exemple : a && b && (TRUE || a || c) → 4

import ard
from ard import Ard


class ExoboolVars(Ard):
    """
    Analyseur avec action sémantique : comptage des occurrences de variables (IDENT).
    Chaque méthode retourne le nombre de variables rencontrées dans la sous-expression.
    """

    def __init__(self):
        self._axiom = self._E

    def _E(self):
        """E → T E'  :  somme des variables dans T et E'"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            count = self._T()
            count += self._Ep()
            return count
        else:
            raise ard.SyntaxError("NO_RULE", "E", self._current)

    def _Ep(self):
        """E' → || T E' | ε"""
        if self._current.type in ('OR',):
            self._next()
            count = self._T()
            count += self._Ep()
            return count
        elif self._current.type in ('CLOSE_BRACKET', 'EOD'):
            return 0
        else:
            raise ard.SyntaxError("NO_RULE", "Ep", self._current)

    def _T(self):
        """T → F T'  :  somme des variables dans F et T'"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            count = self._F()
            count += self._Tp()
            return count
        else:
            raise ard.SyntaxError("NO_RULE", "T", self._current)

    def _Tp(self):
        """T' → && F T' | ε"""
        if self._current.type in ('AND',):
            self._next()
            count = self._F()
            count += self._Tp()
            return count
        elif self._current.type in ('OR', 'CLOSE_BRACKET', 'EOD'):
            return 0
        else:
            raise ard.SyntaxError("NO_RULE", "Tp", self._current)

    def _F(self):
        """F → ! F | ( E ) | CONSTANT | IDENT"""
        if self._current.type == 'CONSTANT':
            self._next()
            return 0  # une constante n'est pas une variable
        elif self._current.type == 'IDENT':
            self._next()
            return 1  # un identificateur = 1 occurrence de variable
        elif self._current.type == 'OPEN_BRACKET':
            self._next()
            count = self._E()
            self._eat('CLOSE_BRACKET')
            return count
        elif self._current.type == 'NOT':
            self._next()
            return self._F()
        else:
            raise ard.SyntaxError("NO_RULE", "F", self._current)


if __name__ == '__main__':
    parser = ExoboolVars()
    from exobool_lexer import ExoboolLexer
    lexer = ExoboolLexer()

    tests = [
        ("a && b && (TRUE || a || c)", 4),
        ("true && false", 0),
        ("a", 1),
        ("!a", 1),
        ("a || b || c", 3),
    ]

    print("=== Compteur de variables ===")
    for text, attendu in tests:
        resultat = parser.parse(text, lexer)
        status = "OK" if resultat == attendu else f"ÉCHEC (obtenu {resultat}, attendu {attendu})"
        print(f"  {text:40s} -> {resultat}  {status}")
