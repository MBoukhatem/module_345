#!/usr/bin/env python3
"""
Labo 2 - Embeddings 101
Transformer des phrases en vecteurs et mesurer leur similarité
"""

import json
from pathlib import Path
from sentence_transformers import SentenceTransformer, util

def main():
    """Fonction principale pour le Labo 2"""
    print("=" * 80)
    print("LABO 2 - EMBEDDINGS 101")
    print("Transformation de phrases en vecteurs et mesure de similarité")
    print("=" * 80)
    print()

    # Créer le dossier de résultats
    Path("resultats").mkdir(exist_ok=True)

    # Charger le modèle d'embeddings
    print("📦 Chargement du modèle d'embeddings...")
    print("   Modèle : all-MiniLM-L6-v2")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    print("✅ Modèle chargé")
    print()

    # Phrases à comparer
    phrases = {
        "s1": "assurance habitation",
        "s2": "contrat d'assurance maison",
        "s3": "voiture électrique"
    }

    print("📝 Phrases à analyser :")
    for key, phrase in phrases.items():
        print(f"   {key}: \"{phrase}\"")
    print()

    # Générer les embeddings
    print("🔄 Génération des embeddings...")
    embeddings = {}
    for key, phrase in phrases.items():
        embedding = model.encode(phrase)
        embeddings[key] = embedding
        print(f"   ✅ {key}: vecteur de dimension {len(embedding)}")
    print()

    # Calculer les similarités
    print("=" * 80)
    print("CALCUL DES SIMILARITÉS COSINUS")
    print("=" * 80)
    print()

    # Similarité s1 <-> s2 (sémantiquement proches)
    sim_s1_s2 = util.cos_sim(embeddings["s1"], embeddings["s2"]).item()
    print(f"📊 Similarité entre s1 et s2:")
    print(f"   \"{phrases['s1']}\" ↔ \"{phrases['s2']}\"")
    print(f"   Score: {sim_s1_s2:.4f}")
    print(f"   💡 Interprétation: Très similaires (même domaine sémantique)")
    print()

    # Similarité s1 <-> s3 (sémantiquement éloignées)
    sim_s1_s3 = util.cos_sim(embeddings["s1"], embeddings["s3"]).item()
    print(f"📊 Similarité entre s1 et s3:")
    print(f"   \"{phrases['s1']}\" ↔ \"{phrases['s3']}\"")
    print(f"   Score: {sim_s1_s3:.4f}")
    print(f"   💡 Interprétation: Peu similaires (domaines différents)")
    print()

    # Similarité s2 <-> s3
    sim_s2_s3 = util.cos_sim(embeddings["s2"], embeddings["s3"]).item()
    print(f"📊 Similarité entre s2 et s3:")
    print(f"   \"{phrases['s2']}\" ↔ \"{phrases['s3']}\"")
    print(f"   Score: {sim_s2_s3:.4f}")
    print(f"   💡 Interprétation: Peu similaires (domaines différents)")
    print()

    # Tableau récapitulatif
    print("=" * 80)
    print("TABLEAU RÉCAPITULATIF DES SIMILARITÉS")
    print("=" * 80)
    print()
    print("┌─────────────────────────────────────┬──────────────────┬────────────────┐")
    print("│ Paire de phrases                    │ Score Similarité │ Interprétation │")
    print("├─────────────────────────────────────┼──────────────────┼────────────────┤")
    print(f"│ s1 ↔ s2 (assurance/contrat)        │ {sim_s1_s2:>16.4f} │ Très similaire │")
    print(f"│ s1 ↔ s3 (assurance/voiture)        │ {sim_s1_s3:>16.4f} │ Peu similaire  │")
    print(f"│ s2 ↔ s3 (contrat/voiture)          │ {sim_s2_s3:>16.4f} │ Peu similaire  │")
    print("└─────────────────────────────────────┴──────────────────┴────────────────┘")
    print()

    # Interprétation détaillée
    print("=" * 80)
    print("INTERPRÉTATION DES RÉSULTATS")
    print("=" * 80)
    print()
    print("📌 Échelle de similarité cosinus :")
    print("   • 1.0    = Identiques")
    print("   • 0.8+   = Très similaires (même domaine sémantique)")
    print("   • 0.5-0.8 = Similaires")
    print("   • 0.3-0.5 = Peu similaires")
    print("   • < 0.3   = Très différents")
    print()

    print("💡 Observations :")
    print(f"   1. s1 et s2 ont un score de {sim_s1_s2:.4f} car elles parlent")
    print("      toutes deux d'assurance/contrat lié à l'habitation.")
    print()
    print(f"   2. s1 et s3 ont un score de {sim_s1_s3:.4f} car elles traitent")
    print("      de domaines complètement différents (assurance vs automobile).")
    print()
    print(f"   3. s2 et s3 ont un score de {sim_s2_s3:.4f} pour les mêmes raisons")
    print("      (contrat d'assurance vs voiture électrique).")
    print()

    # Sauvegarder les résultats
    resultats = {
        "labo": "Labo 2 - Embeddings 101",
        "modele": "all-MiniLM-L6-v2",
        "dimension_vecteurs": len(embeddings["s1"]),
        "phrases": phrases,
        "similarites": {
            "s1_s2": {
                "score": float(sim_s1_s2),
                "phrase1": phrases["s1"],
                "phrase2": phrases["s2"],
                "interpretation": "Très similaires (même domaine sémantique)"
            },
            "s1_s3": {
                "score": float(sim_s1_s3),
                "phrase1": phrases["s1"],
                "phrase2": phrases["s3"],
                "interpretation": "Peu similaires (domaines différents)"
            },
            "s2_s3": {
                "score": float(sim_s2_s3),
                "phrase1": phrases["s2"],
                "phrase2": phrases["s3"],
                "interpretation": "Peu similaires (domaines différents)"
            }
        }
    }

    output_file = "resultats/labo2_embeddings.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(resultats, f, ensure_ascii=False, indent=2)

    print("=" * 80)
    print("✅ Labo 2 terminé avec succès !")
    print()
    print(f"📁 Résultats sauvegardés dans : {output_file}")
    print("📝 Utilise ces résultats pour compléter ton rendu.md !")
    print()


if __name__ == "__main__":
    main()
