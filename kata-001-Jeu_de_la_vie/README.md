# Kata 001 — Jeu de la vie

## Énoncé

Implémenter le Jeu de la Vie de Conway sur une grille finie 2D.
Chaque cellule est vivante (1) ou morte (0). À chaque génération, les règles suivantes s'appliquent :
**1.** Une cellule vivante avec moins de 2 voisins vivants meurt (sous-population)
**2.** Une cellule vivante avec plus de 3 voisins vivants meurt (surpopulation)
**3.** Une cellule vivante avec 2 ou 3 voisins vivants survit
**4.** Une cellule morte avec exactement 3 voisins vivants devient vivante

## Ma solution

Interface graphique tkinter avec :
**-** Grille interactive (clic pour activer/désactiver une cellule, hover pour surligner)
**-** Boutons Start / Pause / Reset / Random
**-** Menu déroulant de vitesse (x0.5, x1, x2, x4, x8)
**-** Patterns prédéfinis centrés sur la grille (Glider, Blinker, Block, Toad, Beacon, Pulsar, Pentadecathlon)
**-** Taille de cellule paramétrable via slider (10px à 40px)

Logique découplée de l'interface : **`count_live_neighbors(grid, row, col)`** et **`next_generation(grid)`** reçoivent la grille en paramètre pour faciliter les tests.

## Ce que j'ai appris

**-** Initialisation et configuration d'une fenêtre tkinter
**-** Dessin sur un Canvas (lignes, rectangles, tags)
**-** Gestion des événements souris (**`<Button-1>`**, **`<Motion>`**)
**-** Séparation logique métier / interface pour permettre les tests unitaires
**-** Importance du **`if __name__ == "__main__":`** pour éviter l'exécution au moment de l'import
**-** Écriture de tests pytest en approche TDD (cas nominaux, cas limites, pattern connu)

## Complexité

**-****Temporelle****** : O(n×m) par génération — on parcourt chaque cellule de la grille une fois
**-****Spatiale****** : O(n×m) — on crée une nouvelle grille à chaque génération


## Problèmes rencontrés

| Problème                                                     | Solution                                                                              |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `root.after_cancel()` ne prend pas une fonction en argument | Stocker l'id retourné par `root.after()` dans `after_id`                         |
| `OptionMenu` n'accepte pas `command=` directement         | Utiliser `pattern_var.trace("w", lambda *args: apply_pattern())`                    |
| `Scale` bloquait avec `command=lambda`                    | Passer `command=draw_grid` et ajouter `event=None` en paramètre                  |
| Pytest bloquait au collecting                                 | `root.mainloop()` bloquait l'import — corriger avec `if __name__ == "__main__":` |
| Logique couplée à l'interface, non testable                 | Passer `grid` en paramètre à `count_live_neighbors` et `next_generation`      |
