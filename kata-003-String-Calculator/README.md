
# Kata 003 — String Calculator

## Énoncé

Implémenter une fonction `add(string)` qui prend une chaîne de caractères et retourne la somme des nombres qu'elle contient.

**Règles de base :**

- Chaîne vide → `"0"`
- Séparateurs acceptés : virgule `,` et retour à la ligne `\n`
- Nombre illimité d'arguments

**Séparateur personnalisé :**

- Format : `"//[sep]\n[nombres]"` — ex: `"//;\n1;2"` → `"3"`
- Les séparateurs `.` et `-` sont interdits (conflit avec décimaux et négatifs)

**Erreurs à gérer :**

- Séparateur en fin de chaîne → `"Number expected but EOF found."`
- Deux séparateurs consécutifs → `"Number expected but '[sep]' found at position X."`
- Séparateur inattendu → `"'[sep]' expected but '[autre]' found at position X."`
- `\n` après une virgule → `"Number expected but '\n' found at position X."`
- Nombres négatifs → `"Negative not allowed : -1, -2"`
- Erreurs multiples → tous les messages séparés par `\n`

## Ma solution

Deux fonctions : `stringAdder(numbers)` gère le parsing et la validation, `calculate_sum(number_list)` gère le calcul et les erreurs de valeurs.

`stringAdder` détecte dans l'ordre :

1. Chaîne vide
2. Délimiteur custom (`//sep\n`)
3. Validation que le délimiteur custom n'est pas `.` ou `-`
4. Détection des caractères invalides avec regex
5. Split selon le délimiteur (gestion spéciale pour délimiteurs multi-caractères)

`calculate_sum` collecte toutes les erreurs dans une liste avant de lever une seule `ValueError` avec tous les messages joints par `\n`.

## Ce que j'ai appris

- Syntaxe et logique des regex : classes de caractères `[...]`, négation `[^...]`, groupes de capture `(...)`, `\d`, `\s`
- Différence entre `re.match` (début de string) et `re.search` (n'importe où)
- Utiliser `match.group(1)` pour extraire un groupe capturé et `match.start()` pour la position
- `re.escape()` pour éviter qu'un délimiteur soit interprété comme opérateur regex
- Gestion d'erreurs Python : `try/except`, `raise ValueError`, accumulation d'erreurs dans une liste avant de lever une seule exception
- Importance de l'ordre de validation — détecter les erreurs avant de splitter car le split fait perdre l'information sur les délimiteurs
- Variables globales dangereuses entre appels — toujours initialiser `errors = []` localement
- `pytest.raises` avec regex pour valider précisément le contenu des messages d'erreur
- Séparation des responsabilités : parsing dans `stringAdder`, calcul dans `calculate_sum`

## Complexité

- **Temporelle** : O(n) — on parcourt la string une fois pour valider, une fois pour splitter, une fois pour calculer
- **Spatiale** : O(n) — la liste `number_list` est proportionnelle à la taille de l'input

## Problèmes rencontrés

| Problème                                                                          | Solution                                                                                                |
| ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Regex `[^...]` ne supporte pas les lookahead/lookbehind                          | Interdire `.` et `-` comme délimiteurs custom plutôt que d'essayer de les distinguer par contexte |
| Délimiteur multi-caractères `sep` splitté en caractères individuels          | Condition `len(custom_delimiter) > 1` pour utiliser `re.split(re.escape(delimiter))` sans `[]`    |
| `re.escape(None)` plantait quand pas de délimiteur custom                       | Initialiser `custom_delimiter = None` et conditionner la validation avec `if custom_delimiter:`     |
| Erreurs multiples —`raise` immédiat empêchait de collecter toutes les erreurs | Refactor :`errors.append()` puis `raise ValueError("\n".join(errors))` à la fin                    |
| `errors` en variable globale s'accumulait entre les appels de tests              | Déplacer `errors = []` en variable locale dans chaque fonction                                       |
| Ordre de validation incorrect —`raise` après les `return` jamais atteint     | Toujours placer le `raise errors` avant les `return` de résultat                                   |
| Position du `\n` calculée sur la `,` au lieu du `\n`                        | Utiliser `invalid_inline_match.start() + 1` pour pointer sur le `\n`                                |
