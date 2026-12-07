class Employe:

    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def calculer_salaire(self):
        return self.salaire_base

    def __str__(self):
        return f"{self.__class__.__name__}: {self.nom}"


class Developpeur(Employe):

    def __init__(self, nom, salaire_base, langages, prime_projet):
        super().__init__(nom, salaire_base)
        self.langages = langages
        self.prime_projet = prime_projet

    def calculer_salaire(self):
        bonus_langages = len(self.langages) * 100
        return self.salaire_base + self.prime_projet + bonus_langages


class DataAnalyst(Employe):

    def __init__(self, nom, salaire_base, outils, prime_analyse):
        super().__init__(nom, salaire_base)
        self.outils = outils
        self.prime_analyse = prime_analyse

    def calculer_salaire(self):
        bonus_outils = len(self.outils) * 50
        return self.salaire_base + self.prime_analyse + bonus_outils


if __name__ == "__main__":
    print("=== TD 3: Inheritance and Polymorphism Demo ===\n")

    dev1 = Developpeur("Alice", 3000, ["Python", "JavaScript"], 500)
    dev2 = Developpeur("Bob", 2800, ["Java", "C++", "Python"], 400)
    analyst1 = DataAnalyst("Charlie", 3200, ["Excel", "SQL", "Tableau"], 600)
    analyst2 = DataAnalyst("Diana", 2900, ["Python", "Pandas"], 450)

    employes = [dev1, dev2, analyst1, analyst2]

    print("Salaries of all employees:")
    total = 0
    for employe in employes:
        salaire = employe.calculer_salaire()
        total += salaire
        print(f"{employe}: {salaire}")

    print(f"\nTotal salary: {total}")
    print()

    print("=== Developer details ===")
    print(f"{dev1.nom} knows: {dev1.langages}")
    print(f"{dev1.nom} salary: {dev1.calculer_salaire()}")
    print()

    print("=== Data Analyst details ===")
    print(f"{analyst1.nom} uses: {analyst1.outils}")
    print(f"{analyst1.nom} salary: {analyst1.calculer_salaire()}")
