# tests_nlp.py
from parseur import parse_user_query

def test_nlp():

    exemples = [
        # Phrases plus naturelles, certaines incomplètes
        "Je recherche une alternance dans le domaine du droit à Rabat",
        "Je veux un stage cet été à Casablanca",
        "Je cherche un emploi à Meknès",
        "Un stage de 6 mois en développement",
        "Alternance en communication",
        "Stage à Agadir"
    ]

    for phrase in exemples:
        result = parse_user_query(phrase)
        print(f"Phrase : {phrase}")
        print(f"Critères extraits : {result}\n")

if __name__ == "__main__":
    test_nlp()
