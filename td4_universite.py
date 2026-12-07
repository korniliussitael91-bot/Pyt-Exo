class Etudiant:

    def __init__(self, matricule, nom, prenom, filiere):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.filiere = filiere
        self.notes = {}

    def ajouter_note(self, cours, note):
        self.notes[cours] = note

    def calculer_moyenne(self):
        if len(self.notes) == 0:
            return 0
        return sum(self.notes.values()) / len(self.notes)

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.matricule})"


class Enseignant:

    def __init__(self, nom, prenom, specialite):
        self.nom = nom
        self.prenom = prenom
        self.specialite = specialite

    def __str__(self):
        return f"Prof. {self.prenom} {self.nom} ({self.specialite})"


class Cours:

    def __init__(self, code, nom, enseignant):
        self.code = code
        self.nom = nom
        self.enseignant = enseignant
        self.etudiants = []

    def inscrire_etudiant(self, etudiant):
        if etudiant not in self.etudiants:
            self.etudiants.append(etudiant)

    def __str__(self):
        return f"{self.code}: {self.nom} - {self.enseignant}"


class Departement:

    def __init__(self, nom):
        self.nom = nom
        self.enseignants = []
        self.cours = []

    def ajouter_enseignant(self, enseignant):
        if enseignant not in self.enseignants:
            self.enseignants.append(enseignant)

    def ajouter_cours(self, cours):
        if cours not in self.cours:
            self.cours.append(cours)

    def __str__(self):
        return f"Departement de {self.nom}"


class Universite:

    def __init__(self, nom):
        self.nom = nom
        self.departements = []

    def ajouter_departement(self, departement):
        if departement not in self.departements:
            self.departements.append(departement)

    def afficher_info(self):
        print(f"=== {self.nom} ===")
        print(f"Number of departments: {len(self.departements)}")
        for dept in self.departements:
            print(f"\n{dept}")
            print(f"  Teachers ({len(dept.enseignants)}):")
            for ens in dept.enseignants:
                print(f"    - {ens}")
            print(f"  Courses ({len(dept.cours)}):")
            for cours in dept.cours:
                print(f"    - {cours}")
                print(f"      Students ({len(cours.etudiants)}):")
                for etu in cours.etudiants:
                    print(f"        * {etu}")


if __name__ == "__main__":
    print("=== TD 4: University Management Demo ===\n")

    universite = Universite("Universite de Paris")

    dept_info = Departement("Informatique")
    dept_math = Departement("Mathematiques")

    prof1 = Enseignant("Dupont", "Jean", "Python")
    prof2 = Enseignant("Martin", "Marie", "Algorithmes")
    prof3 = Enseignant("Bernard", "Pierre", "Statistiques")

    dept_info.ajouter_enseignant(prof1)
    dept_info.ajouter_enseignant(prof2)
    dept_math.ajouter_enseignant(prof3)

    cours_python = Cours("INFO101", "Python Programming", prof1)
    cours_algo = Cours("INFO102", "Algorithms", prof2)
    cours_stats = Cours("MATH201", "Statistics", prof3)

    dept_info.ajouter_cours(cours_python)
    dept_info.ajouter_cours(cours_algo)
    dept_math.ajouter_cours(cours_stats)

    etu1 = Etudiant("1001", "Leroy", "Alice", "Informatique")
    etu2 = Etudiant("1002", "Petit", "Bob", "Informatique")
    etu3 = Etudiant("1003", "Moreau", "Charlie", "Mathematiques")

    cours_python.inscrire_etudiant(etu1)
    cours_python.inscrire_etudiant(etu2)
    cours_algo.inscrire_etudiant(etu1)
    cours_stats.inscrire_etudiant(etu3)

    etu1.ajouter_note("Python Programming", 15)
    etu1.ajouter_note("Algorithms", 12)
    etu2.ajouter_note("Python Programming", 14)
    etu3.ajouter_note("Statistics", 16)

    universite.ajouter_departement(dept_info)
    universite.ajouter_departement(dept_math)

    universite.afficher_info()

    print("\n=== Student Averages ===")
    print(f"{etu1}: Average = {etu1.calculer_moyenne()}")
    print(f"{etu2}: Average = {etu2.calculer_moyenne()}")
    print(f"{etu3}: Average = {etu3.calculer_moyenne()}")
