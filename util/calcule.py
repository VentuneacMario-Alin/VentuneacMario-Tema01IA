from scipy.spatial import distance

def manhattan_manual(v1, v2):
    distanta = 0.0
    for i in range(len(v1)):
        diferenta = v1[i] - v2[i]
        distanta += abs(diferenta)
    return distanta

def manhattan_scipy(v1, v2):
    """
    Calculează distanța Manhattan folosind funcția cityblock din scipy.
    """
    return distance.cityblock(v1, v2)