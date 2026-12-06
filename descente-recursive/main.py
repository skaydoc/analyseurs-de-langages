# main.py - Tests des analyseurs d'expressions booléennes

import ard
from exobool_lexer import ExoboolLexer
from exobool_ard import ExoboolArd
from exobool_eval import ExoboolEval
from exobool_vars import ExoboolVars
from exobool_nested import ExoboolNested
from exobool_postfix import ExoboolPostfix

lexer = ExoboolLexer()

# --- Test du lexer ---
print("--- Lexer ---")
for expr in ["true && false", "a || b && !c", "(TRUE || FALSE) && x"]:
    print(f"  {expr} -> {list(lexer.tokenize(expr))}")

# --- Test du parser ---
print("\n--- Parser ---")
for expr in ["a && b", "true || false", "!a && (b || c)", "(a || b) && (c || d)"]:
    try:
        ExoboolArd().parse(expr, lexer)
        print(f"  {expr} -> OK")
    except (ard.SyntaxError, ard.ParserException) as e:
        print(f"  {expr} -> ECHEC: {e}")

for expr in ["a &&", "&& b", "(a || b"]:
    try:
        ExoboolArd().parse(expr, lexer)
        print(f"  {expr} -> ERREUR (devrait etre rejete)")
    except (ard.SyntaxError, ard.ParserException):
        print(f"  {expr} -> rejete (OK)")

# --- Test de l'evaluateur ---
print("\n--- Evaluateur (tout ident = False) ---")
for expr, attendu in [("true", True), ("false", False), ("!false", True),
                       ("true && false", False), ("true || false", True),
                       ("a && b", False), ("a || true", True)]:
    res = ExoboolEval().parse(expr, lexer)
    status = "OK" if res == attendu else f"ECHEC (attendu {attendu})"
    print(f"  {expr} -> {res}  {status}")

# --- Test du compteur de variables ---
print("\n--- Compteur de variables ---")
for expr, attendu in [("a && b && (TRUE || a || c)", 4),
                       ("true && false", 0), ("a || b || c", 3)]:
    res = ExoboolVars().parse(expr, lexer)
    status = "OK" if res == attendu else f"ECHEC (attendu {attendu})"
    print(f"  {expr} -> {res}  {status}")

# --- Test de la profondeur d'imbrication ---
print("\n--- Profondeur d'imbrication ---")
for expr, attendu in [("a && b && (TRUE || a || c)", 1),
                       ("a && b && TRUE || a || c", 0),
                       ("( a && b ) || (a && (b || c))", 2)]:
    res = ExoboolNested().parse(expr, lexer)
    status = "OK" if res == attendu else f"ECHEC (attendu {attendu})"
    print(f"  {expr} -> {res}  {status}")

# --- Test du traducteur postfixe ---
print("\n--- Traducteur postfixe ---")
for expr, attendu in [("a&&b", "a b and"),
                       ("a&&b&&c", "a b and c and"),
                       ("a||b&&c", "a b c and or"),
                       ("(a||b)&&c", "a b or c and"),
                       ("(a||b)&&(c||d)", "a b or c d or and")]:
    res = ExoboolPostfix().parse(expr, lexer)
    status = "OK" if res == attendu else f"ECHEC (attendu '{attendu}')"
    print(f"  {expr} -> {res}  {status}")
