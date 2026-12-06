# Traducteur en notation postfixée
# Traduit une expression booléenne infixée en notation postfixée
# Opérateurs : and, or, not   Constantes : true, false (en minuscules)
# Exemples :
#   a&&b           → a b and
#   a||b&&c        → a b c and or
#   (a||b)&&c      → a b or c and
#   (a||b)&&(c||d) → a b or c d or and

import ard
from ard import Ard


class ExoboolPostfix(Ard):
    """
    Analyseur avec action sémantique : traduction en notation postfixée.
    Chaque méthode retourne une chaîne contenant l'expression postfixée correspondante.
    Les attributs hérités dans E' et T' permettent de gérer l'associativité à gauche.
    """

    def __init__(self):
        self._axiom = self._E

    def _E(self):
        """E → T E'  :  retourne la chaîne postfixée"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            val = self._T()
            val = self._Ep(val)
            return val
        else:
            raise ard.SyntaxError("NO_RULE", "E", self._current)

    def _Ep(self, herite):
        """E' → || T E' | ε  :  hérite = opérande gauche accumulée"""
        if self._current.type in ('OR',):
            self._next()
            droite = self._T()
            resultat = f"{herite} {droite} or"
            return self._Ep(resultat)
        elif self._current.type in ('CLOSE_BRACKET', 'EOD'):
            return herite
        else:
            raise ard.SyntaxError("NO_RULE", "Ep", self._current)

    def _T(self):
        """T → F T'  :  retourne la chaîne postfixée"""
        if self._current.type in ('CONSTANT', 'IDENT', 'OPEN_BRACKET', 'NOT'):
            val = self._F()
            val = self._Tp(val)
            return val
        else:
            raise ard.SyntaxError("NO_RULE", "T", self._current)

    def _Tp(self, herite):
        """T' → && F T' | ε  :  hérite = opérande gauche accumulée"""
        if self._current.type in ('AND',):
            self._next()
            droite = self._F()
            resultat = f"{herite} {droite} and"
            return self._Tp(resultat)
        elif self._current.type in ('OR', 'CLOSE_BRACKET', 'EOD'):
            return herite
        else:
            raise ard.SyntaxError("NO_RULE", "Tp", self._current)

    def _F(self):
        """F → ! F | ( E ) | CONSTANT | IDENT"""
        if self._current.type == 'CONSTANT':
            val = str(self._current.value).lower()  # "true" ou "false"
            self._next()
            return val
        elif self._current.type == 'IDENT':
            val = self._current.value
            self._next()
            return val
        elif self._current.type == 'OPEN_BRACKET':
            self._next()
            val = self._E()
            self._eat('CLOSE_BRACKET')
            return val
        elif self._current.type == 'NOT':
            self._next()
            val = self._F()
            return f"{val} not"
        else:
            raise ard.SyntaxError("NO_RULE", "F", self._current)


if __name__ == '__main__':
    parser = ExoboolPostfix()
    from exobool_lexer import ExoboolLexer
    lexer = ExoboolLexer()

    tests = [
        ("a&&b", "a b and"),
        ("a&&b&&c", "a b and c and"),
        ("a||b&&c", "a b c and or"),
        ("(a||b)&&c", "a b or c and"),
        ("(a||b)&&(c||d)", "a b or c d or and"),
        ("!a", "a not"),
        ("!a && b", "a not b and"),
        ("true || false", "true false or"),
    ]

    print("=== Traducteur postfixé ===")
    for text, attendu in tests:
        resultat = parser.parse(text, lexer)
        status = "OK" if resultat == attendu else f"ÉCHEC (obtenu '{resultat}', attendu '{attendu}')"
        print(f"  {text:30s} -> {resultat:30s}  {status}")
