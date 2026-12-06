# Analyseur lexical pour les expressions booléennes à la Java
# Produit des tokens de type CONSTANT, IDENT, NOT, OR, AND, OPEN_BRACKET, CLOSE_BRACKET
# Ignore les espaces, tabulations et fins de ligne entre les tokens

import re


class Token:
    """
    Représente un token (unité lexicale) de l'analyseur.
    Attributs :
        type  : le type du token (str), par ex. 'CONSTANT', 'IDENT', 'AND', ...
        value : la valeur associée au token
    """
    def __init__(self, type, value):
        self.type = type
        self.value = value

    def __str__(self):
        return f"Token(type='{self.type}', value='{self.value}')"

    def __repr__(self):
        return self.__str__()


class ExoboolLexer:
    """
    Analyseur lexical pour les expressions booléennes à la Java.

    Tokens reconnus :
        CONSTANT      : true | false (insensible à la casse) → valeur Python bool
        IDENT         : [A-Za-z](_?[A-Za-z0-9])*
        NOT           : !
        OR            : ||
        AND           : &&
        OPEN_BRACKET  : (
        CLOSE_BRACKET : )

    Les espaces, tabulations et fins de ligne sont ignorés entre les tokens.
    """

    # Liste ordonnée de (type_token, motif_regex)
    # CONSTANT utilise une alternation explicite pour éviter les problèmes de flag (?i)
    _TOKEN_SPEC = [
        ('CONSTANT', r'\b([Tt][Rr][Uu][Ee]|[Ff][Aa][Ll][Ss][Ee])\b'),
        ('IDENT',    r'[A-Za-z](_?[A-Za-z0-9])*'),
        ('AND',      r'&&'),
        ('OR',       r'\|\|'),
        ('NOT',      r'!'),
        ('OPEN_BRACKET',  r'\('),
        ('CLOSE_BRACKET', r'\)'),
        ('SKIP',     r'[ \t\n\r]+'),
    ]

    _MASTER_PATTERN = re.compile(
        '|'.join(f'(?P<{name}>{pattern})' for name, pattern in _TOKEN_SPEC)
    )

    def tokenize(self, text):
        """
        Générateur produisant les Token à partir du texte en entrée.
        Ne produit PAS de token EOD : c'est le framework ard.py qui gère la fin de données.
        
        Lève ValueError si un caractère non reconnu est rencontré.
        """
        pos = 0
        for match in self._MASTER_PATTERN.finditer(text):
            if match.start() != pos:
                bad = text[pos:match.start()]
                raise ValueError(f"Caractère(s) inattendu(s) : '{bad}' à la position {pos}")
            pos = match.end()

            kind = match.lastgroup
            value = match.group()

            if kind == 'SKIP':
                continue
            elif kind == 'CONSTANT':
                value = value.lower() == 'true'

            yield Token(kind, value)

        if pos != len(text):
            bad = text[pos:]
            raise ValueError(f"Caractère(s) inattendu(s) : '{bad}' à la position {pos}")


if __name__ == '__main__':
    lexer = ExoboolLexer()
    tests = [
        "true && false",
        "a || b && !c",
        "(TRUE || FALSE) && ident_1",
        "!a && (b || c)",
        "a && b && (TRUE || a || c)",
    ]
    for text in tests:
        print(f"Entrée : {text}")
        for token in lexer.tokenize(text):
            print(f"  {token}")
        print()
