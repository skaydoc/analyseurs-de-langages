# Analyseurs de langages

Deux séries d’exercices Python transforment des expressions en valeurs, en notations postfixées ou en mesures de complexité. Les scripts `main.py` montrent les entrées, les résultats obtenus et les valeurs attendues.

## Exécuter les exercices

```sh
python -m venv .venv
```

Activer l’environnement avec `.venv\Scripts\Activate.ps1` dans PowerShell ou `. .venv/bin/activate` dans un shell POSIX. Depuis le dossier du projet, lancer ensuite les deux démonstrations.

```sh
python -m pip install -r requirements.txt
python descente-recursive/main.py
python grammaires-sly/main.py
```

| Série | Exemples et résultats |
| --- | --- |
| `descente-recursive/` | Analyse des opérateurs booléens, comptage des variables, profondeur des parenthèses et traduction postfixée. Par exemple, `a && b` devient `a b and`. |
| `grammaires-sly/` | Analyseurs lexicaux et syntaxiques construits avec SLY. Pour les fonctions de l’exercice, `f(1,g(2))` vaut 7. |
| `grammaires-sly/anbn.py` | Console interactive pour le langage aⁿbⁿ. Entrer `aaabbb` pour obtenir 3, puis envoyer une fin de fichier pour quitter. |

Les deux séries possèdent leur propre point d’entrée pour garder les imports locaux indépendants.

## Licence

La licence MIT couvre les contributions dont Aymane Harriga détient les droits. Les contributions des coauteurs, les supports de cours, les dépendances et les médias conservent leurs propres conditions. Avant redistribution, confirmer les droits des éléments tiers dont la licence reste indéterminée. [Texte de la licence MIT](LICENSE).
