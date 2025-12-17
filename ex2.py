import logging
import uuid

logging.basicConfig(filename="reservations.log", level=logging.INFO, format="%(asctime)s — %(message)s")

# Exceptions
class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)

class CapaciteDepasseeException(ReservationException): pass
class NombreInvalideException(ReservationException): pass
class NomClientInvalideException(ReservationException): pass

# Classe métier
class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.file_attente = []
        self.reservations = {}

    def reserver(self, nom_client, nb_places):
        if not nom_client.strip():
            raise NomClientInvalideException("Nom du client requis.")
        if nb_places <= 0:
            raise NombreInvalideException("Nombre de places invalide.")
        if self.places_reservees + nb_places > self.capacite:
            identifiant = str(uuid.uuid4())
            self.file_attente.append((identifiant, nom_client, nb_places))
            raise CapaciteDepasseeException(f"Capacité dépassée. {nom_client} ajouté en file d’attente.")

        self.places_reservees += nb_places
        identifiant = str(uuid.uuid4())
        self.reservations[identifiant] = (nom_client, nb_places)
        logging.info(f"Réservation confirmée pour {nom_client} ({nb_places} places). ID={identifiant}")
        print(f"Réservation confirmée pour {nom_client} ({nb_places} places). ID={identifiant}")

    def afficher(self):
        print(f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées")
        if self.file_attente:
            print("File d’attente:")
            for identifiant, nom, nb in self.file_attente:
                print(f"  {nom} ({nb} places) — ID={identifiant}")

    def afficher_reservations(self):
        print("Réservations confirmées:")
        for identifiant, (nom, nb) in self.reservations.items():
            print(f"  ID={identifiant} → {nom} ({nb} places)")

# Exemple d’utilisation
try:
    event = Evenement("Concert", 5)
    event.reserver("", 2)  # Nom vide → exception
except ReservationException as e:
    print("Erreur:", e)
