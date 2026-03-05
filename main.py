from util.calcule import manhattan_manual, manhattan_scipy

def citeste_vectori(nume_fisier):
    with open(nume_fisier, 'r') as f:
       
        procesor = ([float(x) for x in linie.split()] for linie in f)
        return next(procesor), next(procesor)

if __name__ == "__main__":
    date = citeste_vectori("date.txt")
    
    
    print(f"Distanța Manhattan (Manual): {manhattan_manual(*date)}")
    print(f"Distanța Manhattan (SciPy): {manhattan_scipy(*date)}")