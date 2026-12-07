class Etudiant:

    def __init__(self, matricule, nom, prenom, filiere):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.filiere = filiere
        self.notes = []

    def afficher_infos(self):
        print(f"Matricule: {self.matricule}")
        print(f"Nom: {self.nom}")
        print(f"Prenom: {self.prenom}")
        print(f"Filiere: {self.filiere}")
        print(f"Notes: {self.notes}")

    def ajouter_note(self, note):
        self.notes.append(note)

    def calculer_moyenne(self):
        if len(self.notes) == 0:
            return 0
        return sum(self.notes) / len(self.notes)

    def est_admis(self):
        moyenne = self.calculer_moyenne()
        return moyenne >= 10


if __name__ == "__main__":
    print("=== TD 1: Student Management Demo ===\n")

    etudiant1 = Etudiant("12345", "Dupont", "Jean", "Informatique")
    print("Student created:")
    etudiant1.afficher_infos()
    print()

    print("Adding grades: 12, 15, 8, 14")
    etudiant1.ajouter_note(12)
    etudiant1.ajouter_note(15)
    etudiant1.ajouter_note(8)
    etudiant1.ajouter_note(14)
    print()

    print("Student information after adding grades:")
    etudiant1.afficher_infos()
    print()

    moyenne = etudiant1.calculer_moyenne()
    print(f"Average: {moyenne}")
    print()

    if etudiant1.est_admis():
        print("Result: Admitted")
    else:
        print("Result: Not admitted")

    print("\n=== Second student example ===\n")
    etudiant2 = Etudiant("67890", "Martin", "Marie", "Mathematiques")
    etudiant2.ajouter_note(8)
    etudiant2.ajouter_note(9)
    etudiant2.ajouter_note(7)
    print(f"Average: {etudiant2.calculer_moyenne()}")
    if etudiant2.est_admis():
        print("Result: Admitted")
    else:
        print("Result: Not admitted")
