# Lexer sly pour les expressions booléennes (adapté du lexer TDM2)
# Tokens : CONSTANT (true/false → bool), IDENT, NOT, OR, AND, OUVR, FERM

from sly import Lexer


class BoolLexer(Lexer):
    tokens = {CONSTANT, IDENT, NOT, OR, AND, OUVR, FERM}

    # Opérateurs (avant les tokens simples)
    OR  = r'\|\|'
    AND = r'&&'
    NOT = r'!'
    OUVR = r'\('
    FERM = r'\)'

    # Constantes booléennes (avant IDENT pour priorité)
    CONSTANT = r'[Tt][Rr][Uu][Ee]|[Ff][Aa][Ll][Ss][Ee]'

    # Identifiants
    IDENT = r'[A-Za-z](_?[A-Za-z0-9])*'

    # Conversion de la valeur du token CONSTANT en bool Python
    def CONSTANT(self, t):
        t.value = t.value.lower() == 'true'
        return t

    # Ignorer les espaces et tabulations
    ignore = ' \t'

    @_(r'\n+')
    def ignore_newline(self, t):
        self.lineno += len(t.value)

    def error(self, t):
        print(f"Caractère illégal '{t.value[0]}' à la ligne {self.lineno}")
        self.index += 1

