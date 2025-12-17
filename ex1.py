# Hiérarchie d'exceptions financières
class TransactionException(Exception):
    def __init__(self, message):
        super().__init__(message)

class SoldeInsuffisantException(TransactionException):
    def __init__(self, message="Solde insuffisant pour ce retrait."):
        super().__init__(message)

class MontantNegatifException(TransactionException):
    def __init__(self, message="Le montant ne peut pas être négatif."):
        super().__init__(message)

class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    def deposer(self, montant):
        if montant < 0:
            self._logger("Tentative de dépôt négatif")
            raise MontantNegatifException()
        self.solde += montant
        self._logger(f"Dépôt de {montant}€ effectué. Nouveau solde: {self.solde}€")

    def retirer(self, montant):
        if montant > self.solde:
            self._logger("Tentative de retrait avec solde insuffisant")
            raise SoldeInsuffisantException()
        self.solde -= montant
        self._logger(f"Retrait de {montant}€ effectué. Nouveau solde: {self.solde}€")

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")

    def _logger(self, message):
        with open("transactions.log", "a", encoding="utf-8") as f:
            f.write(f"[LOG] {self.nom}: {message}\n")

# Exemple d’utilisation
try:
    compte = CompteBancaire("Alice", 100)
    compte.afficher()
    compte.deposer(-50)   # Déclenche MontantNegatifException
    compte.retirer(150)   # Déclenche SoldeInsuffisantException
except TransactionException as e:
    print("Erreur:", e)
