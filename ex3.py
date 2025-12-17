import os
import logging

logging.basicConfig(filename="erreurs.log", level=logging.ERROR, format="%(asctime)s — %(message)s")

# Exceptions
class CsvException(Exception): pass
class FichierIntrouvableException(CsvException): pass
class LigneInvalideException(CsvException): pass
class PrixNegatifException(CsvException): pass

def charger_csv(chemin):
    if not os.path.exists(chemin):
        raise FichierIntrouvableException("Fichier introuvable.")

    articles = []
    with open(chemin, "r", encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:
                continue  # ignorer lignes vides
            colonnes = ligne.split(";")
            if len(colonnes) != 3:
                raise LigneInvalideException("Format de ligne invalide.")
            try:
                prix = float(colonnes[2])
                if prix <= 0:
                    raise PrixNegatifException("Prix négatif ou nul.")
            except ValueError:
                raise PrixNegatifException("Prix non numérique.")
            articles.append({"id": colonnes[0], "nom": colonnes[1], "prix": prix})
    return articles
