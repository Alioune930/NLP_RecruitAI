# bd.py
import json
from utils import verifier_ou_regenerer_offres

def recuperer_offres():
    path = "c:/Users/user/NLP_RecruitAI/data/offres.json"
    verifier_ou_regenerer_offres(path)
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print("Erreur lors du chargement du fichier offres.json :", e)
        return []

