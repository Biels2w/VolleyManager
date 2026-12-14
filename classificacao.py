def calcular_pontos(sets_a, sets_b):

    if sets_a == 3:

        if sets_b == 2:
            return 2, 1

        return 3, 0

    if sets_b == 3:

        if sets_a == 2:
            return 1, 2

        return 0, 3

    return 0, 0