from parseur import parse_user_query
from bd import recuperer_offres
from matching import match_offres

def nlp_match(phrase_utilisateur: str):
    criteres = parse_user_query(phrase_utilisateur)
    offres = recuperer_offres()
    return {
        "criteres": criteres,
        "resultats": match_offres(criteres, offres)
    }
    
if __name__ == "__main__":
    phrase = "Je cherche un stage de 2 mois en cybersécurité à Rabat cet été"
    resultat = nlp_match(phrase)

    print("Critères extraits :", resultat["criteres"])
    print("\nOffres correspondantes :")
    for offre in resultat["resultats"]:
        print("-", offre["titre"])
