
# Kata 002 — FizzBuzz

## Énoncé

Écrire une fonction qui retourne pour chaque nombre de 1 à 100 :

- `"Fizz"` si le nombre est divisible par 3
- `"Buzz"` si le nombre est divisible par 5
- `"FizzBuzz"` si le nombre est divisible par 3 et par 5
- Le nombre lui-même sinon

**Stage 2 — nouvelles règles :**

- Un nombre est Fizz s'il est divisible par 3 **ou** s'il contient le chiffre 3
- Un nombre est Buzz s'il est divisible par 5 **ou** s'il contient le chiffre 5

Exemple : `53` → `"FizzBuzz"` (contient 5 et 3), `35` → `"FizzBuzzBuzz"` (contient 3 et 5, et divisible par 5)

## Ma solution

Deux fonctions séparées `fizzbuzz_stage1(n)` et `fizzbuzz_stage2(n)`.

Le stage 1 concatène directement `"Fizz"` et `"Buzz"` selon les conditions de divisibilité.

Le stage 2 utilise deux variables distinctes `Fizz` et `Buzz` qui s'accumulent indépendamment, puis sont concaténées dans le bon ordre en fin de fonction.

## Ce que j'ai appris

- Séparer les stages en fonctions distinctes pour garder un code lisible
- Utiliser `return result or str(n)` comme raccourci élégant pour retourner le nombre si aucune condition n'est remplie
- L'importance de l'ordre de concaténation dans les règles métier

## Complexité

- **Temporelle** : O(log n) — la boucle `for digit in str(n)` parcourt les chiffres de `n`
- **Spatiale** : O(log n) — la string résultat peut grandir avec le nombre de chiffres répétés (ex: `333` → `"FizzFizzFizzFizz"`)

## Problèmes rencontrés

| Problème                                            | Solution                                                                                          |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Mauvais ordre de concaténation Fizz/Buzz au stage 2 | Utiliser deux variables séparées `Fizz` et `Buzz` concaténées dans le bon ordre à la fin |
