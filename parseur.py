import spacy
import re

nlp = spacy.load("fr_core_news_md")

TYPES_SYNONYMES = {
    "stage": ["stage", "stages", "internat", "internship", "trainee"],
    "alternance": ["alternance", "apprentissage", "work-study", "dual training"],
    "emploi": ["emploi", "job", "poste", "travail", "work", "position", "career"],
    "freelance": ["freelance", "independant", "self-employed", "contractor"]
}

DOMAINES = [
    "cybersécurité", "data science", "informatique", "réseaux", "développement", "cloud",
    "design", "marketing", "ia", "intelligence artificielle",
    "ressources humaines", "finance", "comptabilité", "gestion", "logistique",
    "commerce", "vente", "juridique", "droit", "communication", "journalisme",
    "traduction", "enseignement", "architecture", "bâtiment", "agriculture",
    "santé", "médical", "pharmacie", "psychologie", "sociologie", "tourisme",
    "hôtellerie", "restauration", "événementiel", "art", "mode", "musique",
    "cinéma", "théâtre", "environnement", "énergie", "industrie"
]

LIEUX_CONNUS = [
    "rabat", "casablanca", "fes", "marrakech", "tanger", "agadir", "meknes", "oujda", "kenitra", "tetouan",
    "laayoune", "safi", "el jadida", "nador", "berkane"
]

PERIODES = ["hiver", "printemps", "ete", "automne", "juillet", "aout", "septembre", "juin", "mai"]

def parse_user_query(phrase: str) -> dict:
    doc = nlp(phrase)

    result = {
        "type": None,
        "durée": None,
        "domaine": None,
        "lieu": None,
        "période": None
    }

    tokens = [token.lemma_.lower() for token in doc]

    # Type
    for cle, syns in TYPES_SYNONYMES.items():
        if any(s in tokens for s in syns):
            result["type"] = cle
            break

    # Durée
    duree_match = re.search(r"\b(\d+)\s*(mois|semaines?|jours?)\b", phrase, re.IGNORECASE)
    if duree_match:
        result["durée"] = duree_match.group()

    # Domaine
    for domaine in DOMAINES:
        if domaine.lower() in phrase.lower():
            result["domaine"] = domaine
            break

    # Lieu (via spaCy ou fallback)
    for ent in doc.ents:
        if ent.label_ == "LOC":
            result["lieu"] = ent.text
            break
    if not result["lieu"]:
        for loc in LIEUX_CONNUS:
            if loc in tokens:
                result["lieu"] = loc
                break

    # Période
    for per in PERIODES:
        if per in tokens:
            result["période"] = per
            break

    return result