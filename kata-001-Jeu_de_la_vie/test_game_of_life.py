from Kata001 import count_live_neighbors, next_generation

# count_live_neighbors
def test_cellule_isolee_a_zero_voisins():
    grid = [[0,0,0],[0,1,0],[0,0,0]]
    assert count_live_neighbors(grid, 1, 1) == 0

def test_cellule_avec_trois_voisins():
    grid = [[1,1,0],[1,0,0],[0,0,0]]
    assert count_live_neighbors(grid, 1, 1) == 3

def test_bord_haut_gauche():
    grid = [[1,1,0],[1,0,0],[0,0,0]]
    assert count_live_neighbors(grid, 0, 0) == 2

# next_generation — règles de Conway
def test_sous_population_meurt():
    grid = [[0,0,0],[0,1,0],[0,0,0]]
    assert next_generation(grid)[1][1] == 0

def test_survie_avec_deux_voisins():
    grid = [[1,1,0],[0,1,0],[0,0,0]]
    assert next_generation(grid)[1][1] == 1

def test_naissance_avec_trois_voisins():
    grid = [[1,1,0],[1,0,0],[0,0,0]]
    assert next_generation(grid)[1][1] == 1

def test_surpopulation_meurt():
    grid = [[1,1,1],[1,1,0],[0,0,0]]
    assert next_generation(grid)[1][1] == 0

# pattern connu — blinker
def test_blinker_oscillation():
    grid = [[0,0,0,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,0,0,0]]
    next_gen = next_generation(grid)
    assert next_gen[2][1] == 1
    assert next_gen[2][2] == 1
    assert next_gen[2][3] == 1