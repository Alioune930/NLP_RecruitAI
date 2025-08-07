def match_offres(criteres, offres):
    resultats = []
    for offre in offres:
        match = True
        for cle, valeur in criteres.items():
            if valeur and cle in offre and valeur.lower() not in str(offre[cle]).lower():
                match = False
                break
        if match:
            resultats.append(offre)
    return resultats