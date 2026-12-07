class CompteBancaire:

    def __init__(self, titulaire, solde_initial=0):
        self.titulaire = titulaire
        self.__solde = solde_initial

    @property
    def solde(self):
        return self.__solde

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__solde += montant
        print(f"Deposited: {montant}")

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if montant > self.__solde:
            raise ValueError("Insufficient balance")
        self.__solde -= montant
        print(f"Withdrawn: {montant}")

    def afficher_solde(self):
        print(f"Balance: {self.__solde}")


if __name__ == "__main__":
    print("=== TD 2: Bank Management Demo ===\n")

    compte1 = CompteBancaire("Jean Dupont", 1000)
    print(f"Account created for: {compte1.titulaire}")
    compte1.afficher_solde()
    print()

    print("Deposit 500:")
    compte1.deposer(500)
    compte1.afficher_solde()
    print()

    print("Withdraw 200:")
    compte1.retirer(200)
    compte1.afficher_solde()
    print()

    print("Try to withdraw 2000 (more than balance):")
    try:
        compte1.retirer(2000)
    except ValueError as e:
        print(f"Error: {e}")
    compte1.afficher_solde()
    print()

    print(f"Balance via property: {compte1.solde}")
    print()

    print("Try to deposit -100 (negative amount):")
    try:
        compte1.deposer(-100)
    except ValueError as e:
        print(f"Error: {e}")
    print()

    print("=== Second account example ===\n")
    compte2 = CompteBancaire("Marie Martin")
    print(f"Account created for: {compte2.titulaire}")
    compte2.afficher_solde()
    compte2.deposer(300)
    compte2.afficher_solde()
