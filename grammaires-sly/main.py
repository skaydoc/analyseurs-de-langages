# main.py — Tests centralisés pour le TDM3
# Lance les tests automatiques pour tous les exercices

from fns import FonctionsLexer
from bool_lexer import BoolLexer

from exo1_q1 import FonctionsParser
from exo1_q2 import FonctionsParserNbConst
from exo1_q3 import FonctionsParserEval
from exo1_q4 import FonctionsParserDepth
from exo1_q5 import FonctionsParserCombined
from exo2_q1 import BoolParser
from exo2_q2 import BoolParserEval


def test_exo1():
    """Tests pour l'exercice 1 — Langage des fonctions f, g, c"""
    fns_lexer = FonctionsLexer()

    # Jeu de tests : (expression, nb_const attendu, valeur attendue, profondeur attendue)
    tests = [
        ("5",              1,  5,  0),
        ("g(5)",           1,  15, 1),
        ("g(g(5))",        1,  45, 2),
        ("f(1,2)",         2,  3,  1),
        ("f(1,g(2))",      2,  7,  2),
        ("g(f(1,2))",      2,  9,  2),
        ("f(g(f(1,2)),f(3,4))", 4, 16, 3),
    ]

    # --- Q1 : analyse seule (pas d'action sémantique) ---
    print("=" * 60)
    print("Exercice 1 — Q1 : Parser sans action sémantique")
    print("=" * 60)
    parser_q1 = FonctionsParser()
    for expr, *_ in tests:
        result = parser_q1.parse(fns_lexer.tokenize(expr))
        print(f"  {expr:30s} -> {result} (attendu None)")

    # --- Q2 : nombre de constantes ---
    print()
    print("=" * 60)
    print("Exercice 1 — Q2 : Nombre de constantes")
    print("=" * 60)
    parser_q2 = FonctionsParserNbConst()
    for expr, nb_attendu, *_ in tests:
        result = parser_q2.parse(fns_lexer.tokenize(expr))
        status = "OK" if result == nb_attendu else f"ÉCHEC (obtenu {result})"
        print(f"  {expr:30s} -> {result:3d}  {status}")

    # --- Q3 : évaluation ---
    print()
    print("=" * 60)
    print("Exercice 1 — Q3 : Évaluation (g=×3, f=+)")
    print("=" * 60)
    parser_q3 = FonctionsParserEval()
    for expr, _, val_attendu, *_ in tests:
        result = parser_q3.parse(fns_lexer.tokenize(expr))
        status = "OK" if result == val_attendu else f"ÉCHEC (obtenu {result})"
        print(f"  {expr:30s} -> {result:5d}  {status}")

    # --- Q4 : profondeur d'imbrication ---
    print()
    print("=" * 60)
    print("Exercice 1 — Q4 : Profondeur max d'imbrication")
    print("=" * 60)
    parser_q4 = FonctionsParserDepth()
    for expr, _, _, depth_attendu in tests:
        result = parser_q4.parse(fns_lexer.tokenize(expr))
        status = "OK" if result == depth_attendu else f"ÉCHEC (obtenu {result})"
        print(f"  {expr:30s} -> {result:3d}  {status}")

    # --- Q5 : triplet combiné ---
    print()
    print("=" * 60)
    print("Exercice 1 — Q5 : Triplet combiné (nb, valeur, profondeur)")
    print("=" * 60)
    parser_q5 = FonctionsParserCombined()
    for expr, nb_attendu, val_attendu, depth_attendu in tests:
        result = parser_q5.parse(fns_lexer.tokenize(expr))
        nb, val, depth = result
        ok_nb = nb == nb_attendu
        ok_val = val == val_attendu
        ok_depth = depth == depth_attendu
        status = "OK" if (ok_nb and ok_val and ok_depth) else "ÉCHEC"
        print(f"  {expr:30s} -> ({nb}, {val}, {depth})  {status}")


def test_exo2():
    """Tests pour l'exercice 2 — Expressions booléennes"""
    bool_lexer = BoolLexer()

    # --- Q1 : analyse seule ---
    print()
    print("=" * 60)
    print("Exercice 2 — Q1 : Parser booléen sans action sémantique")
    print("=" * 60)
    parser_q1 = BoolParser()
    bool_tests_simple = [
        "true",
        "false",
        "!false",
        "true && false",
        "true || false",
        "a && b",
        "!(false || false)",
        "true && !false",
    ]
    for expr in bool_tests_simple:
        result = parser_q1.parse(bool_lexer.tokenize(expr))
        print(f"  {expr:30s} -> {result} (attendu None)")

    # --- Q2 : évaluation booléenne ---
    print()
    print("=" * 60)
    print("Exercice 2 — Q2 : Évaluation booléenne")
    print("=" * 60)
    parser_q2 = BoolParserEval()
    bool_tests = [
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
    for expr, attendu in bool_tests:
        result = parser_q2.parse(bool_lexer.tokenize(expr))
        status = "OK" if result == attendu else f"ÉCHEC (obtenu {result}, attendu {attendu})"
        print(f"  {expr:30s} -> {str(result):6s} {status}")


if __name__ == '__main__':
    test_exo1()
    test_exo2()
    print()
    print("=" * 60)
    print("Tous les tests terminés.")
    print("=" * 60)
