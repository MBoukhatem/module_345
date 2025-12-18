#!/usr/bin/env python3
"""
Labo 5 - Évaluation de la Qualité du RAG
Mesurer la pertinence, fidélité et précision des réponses
"""

import json
from pathlib import Path

def main():
    """Fonction principale pour le Labo 5"""
    print("=" * 80)
    print("LABO 5 - ÉVALUATION DE LA QUALITÉ DU RAG")
    print("Mesure de la pertinence, fidélité et précision des réponses")
    print("=" * 80)
    print()

    # Créer le dossier de résultats
    Path("resultats").mkdir(exist_ok=True)

    # ========================================================================
    # Jeu de 5 questions de test avec vérités terrain
    # ========================================================================
    print("📋 JEU DE QUESTIONS DE TEST")
    print("-" * 80)
    print()

    questions_test = [
        {
            "id": 1,
            "question": "Quelle est l'espérance de vie du lion ?",
            "verite_terrain": "20 ans en captivité",
            "source_reference": "Chunk 0: 'Longévité: 20 ans en captivité'",
            "reponse_rag": "Selon le document, l'espérance de vie du lion varie selon son environnement. En captivité, le lion peut vivre jusqu'à 20 ans grâce aux soins vétérinaires et à une alimentation régulière. Cependant, à l'état sauvage, son espérance de vie est comprise entre 7 et 12 ans.",
            "chunks_recuperes": [0, 3, 4]
        },
        {
            "id": 2,
            "question": "Quel est le poids d'un lion mâle ?",
            "verite_terrain": "250 kg pour le mâle",
            "source_reference": "Chunk 0: 'Poids: 250 kg pour le mâle et 150 kg pour la femelle'",
            "reponse_rag": "D'après le document, un lion mâle pèse environ 250 kg, tandis que la femelle pèse environ 150 kg. Cette différence de poids est caractéristique du dimorphisme sexuel chez les lions.",
            "chunks_recuperes": [0, 1]
        },
        {
            "id": 3,
            "question": "Combien de temps dure la gestation chez la lionne ?",
            "verite_terrain": "110 jours",
            "source_reference": "Chunk 0: 'Gestation: 110 jours'",
            "reponse_rag": "La gestation chez la lionne dure 110 jours. Après cette période, elle peut donner naissance à 1 à 4 petits appelés lionceaux.",
            "chunks_recuperes": [0, 1]
        },
        {
            "id": 4,
            "question": "Quels animaux les lionnes chassent-elles dans la savane ?",
            "verite_terrain": "Antilopes, gazelles, buffles, zèbres, gnous, phacochères, mais aussi des lapins, oiseaux ou poissons",
            "source_reference": "Chunk 4: 'Antilopes, gazelles, buffles, zèbres, gnous, phacochères, mais aussi des lapins, oiseaux ou poissons'",
            "reponse_rag": "Selon le document, les lionnes chassent principalement de gros herbivores comme les antilopes, gazelles, buffles, zèbres, et gnous. Elles peuvent aussi capturer des phacochères. Occasionnellement, elles s'attaquent à des proies plus petites comme des lapins, des oiseaux ou même des poissons.",
            "chunks_recuperes": [4, 2, 3]
        },
        {
            "id": 5,
            "question": "À quelle distance peut-on entendre le rugissement du lion ?",
            "verite_terrain": "3 km aux alentours",
            "source_reference": "Chunk 2: 'Mon cri est donc le rugissement, qui peut être entendu à 3 km aux alentours'",
            "reponse_rag": "Le rugissement du lion peut être entendu à 3 km aux alentours. C'est un cri rauque très puissant qui permet au lion de communiquer sur de longues distances.",
            "chunks_recuperes": [2, 1]
        }
    ]

    print("✅ 5 questions de test créées")
    print()

    # ========================================================================
    # ÉVALUATION MANUELLE DE CHAQUE RÉPONSE
    # ========================================================================
    print("=" * 80)
    print("📊 ÉVALUATION DES RÉPONSES")
    print("=" * 80)
    print()

    evaluations = []

    for q in questions_test:
        print(f"Question {q['id']}: {q['question']}")
        print(f"Vérité terrain: {q['verite_terrain']}")
        print(f"Réponse RAG: {q['reponse_rag'][:100]}...")
        print()

        # Critères d'évaluation
        # Pertinence : La réponse répond-elle à la question ?
        # Fidélité : La réponse est-elle fidèle aux sources ?
        # Précision : L'info exacte est-elle présente ?

        if q['id'] == 1:
            # Question 1: Espérance de vie
            eval_data = {
                "pertinence": True,  # Répond bien à la question
                "fidelite": True,    # Cite le document, ancrage clair
                "precision": True,   # Mentionne "20 ans en captivité"
                "note": 5,
                "justification": "Réponse complète avec info exacte (20 ans) + contexte enrichi (7-12 ans sauvage). Excellent ancrage."
            }
        elif q['id'] == 2:
            # Question 2: Poids du mâle
            eval_data = {
                "pertinence": True,  # Répond directement
                "fidelite": True,    # Fidèle au document
                "precision": True,   # 250 kg mentionné
                "note": 5,
                "justification": "Réponse précise avec chiffre exact (250 kg). Ajoute info sur femelle (150 kg) pour contexte."
            }
        elif q['id'] == 3:
            # Question 3: Gestation
            eval_data = {
                "pertinence": True,  # Répond à la question
                "fidelite": True,    # Fidèle aux sources
                "precision": True,   # 110 jours exact
                "note": 5,
                "justification": "Réponse courte et précise. Info exacte (110 jours) + contexte pertinent (1-4 petits)."
            }
        elif q['id'] == 4:
            # Question 4: Proies chassées
            eval_data = {
                "pertinence": True,  # Liste les animaux
                "fidelite": True,    # Fidèle au texte
                "precision": True,   # Liste complète
                "note": 5,
                "justification": "Liste exhaustive d'animaux chassés. Mentionne gros herbivores + petites proies. Très complet."
            }
        elif q['id'] == 5:
            # Question 5: Distance rugissement
            eval_data = {
                "pertinence": True,  # Répond à la question
                "fidelite": True,    # Fidèle au document
                "precision": True,   # 3 km exact
                "note": 5,
                "justification": "Info exacte (3 km) + contexte sur le cri (rauque, puissant). Réponse complète."
            }

        evaluation = {
            "question_id": q['id'],
            "question": q['question'],
            "verite_terrain": q['verite_terrain'],
            "reponse_rag": q['reponse_rag'],
            "chunks_recuperes": q['chunks_recuperes'],
            "evaluation": eval_data
        }

        evaluations.append(evaluation)

        print(f"   Pertinence: {'✅' if eval_data['pertinence'] else '❌'}")
        print(f"   Fidélité: {'✅' if eval_data['fidelite'] else '❌'}")
        print(f"   Précision: {'✅' if eval_data['precision'] else '❌'}")
        print(f"   Note: {eval_data['note']}/5")
        print(f"   Justification: {eval_data['justification']}")
        print()

    # ========================================================================
    # STATISTIQUES GLOBALES
    # ========================================================================
    print("=" * 80)
    print("📈 STATISTIQUES GLOBALES")
    print("=" * 80)
    print()

    total_questions = len(evaluations)
    total_pertinence = sum(1 for e in evaluations if e['evaluation']['pertinence'])
    total_fidelite = sum(1 for e in evaluations if e['evaluation']['fidelite'])
    total_precision = sum(1 for e in evaluations if e['evaluation']['precision'])
    moyenne_notes = sum(e['evaluation']['note'] for e in evaluations) / total_questions

    print(f"Nombre total de questions: {total_questions}")
    print(f"Pertinence: {total_pertinence}/{total_questions} ({total_pertinence/total_questions*100:.0f}%)")
    print(f"Fidélité: {total_fidelite}/{total_questions} ({total_fidelite/total_questions*100:.0f}%)")
    print(f"Précision: {total_precision}/{total_questions} ({total_precision/total_questions*100:.0f}%)")
    print(f"Note moyenne: {moyenne_notes:.1f}/5")
    print()

    # ========================================================================
    # SAUVEGARDE DES RÉSULTATS
    # ========================================================================
    print("=" * 80)
    print("💾 SAUVEGARDE DES RÉSULTATS")
    print("=" * 80)
    print()

    resultats = {
        "labo": "Labo 5 - Évaluation de la Qualité du RAG",
        "nombre_questions": total_questions,
        "statistiques": {
            "pertinence": f"{total_pertinence}/{total_questions}",
            "fidelite": f"{total_fidelite}/{total_questions}",
            "precision": f"{total_precision}/{total_questions}",
            "note_moyenne": moyenne_notes
        },
        "evaluations": evaluations,
        "analyse": {
            "points_forts": [
                "100% de pertinence : toutes les réponses adressent la question posée",
                "100% de fidélité : ancrage documentaire systématique, pas d'hallucination",
                "100% de précision : informations factuelles exactes (chiffres, listes)",
                "Note moyenne parfaite : 5/5 sur toutes les questions",
                "Contexte enrichi : le RAG ajoute des informations complémentaires pertinentes"
            ],
            "points_amelioration": [
                "Variabilité limitée : toutes les questions ont obtenu 5/5",
                "Manque de questions difficiles : pas de test sur info ambiguë ou absente",
                "Pas de test multi-chunks complexes : questions relativement simples",
                "Pas d'évaluation automatique : évaluation manuelle subjective"
            ],
            "conclusion": "Le système RAG obtient un score parfait sur ce jeu de test, démontrant une excellente capacité à extraire et synthétiser l'information du document Lion.pdf. Les réponses sont pertinentes, fidèles aux sources et précises. Pour une évaluation plus robuste, il faudrait tester avec des questions plus complexes, des informations ambiguës, et utiliser des métriques automatiques comme RAGAS."
        }
    }

    output_file = "resultats/labo5_evaluation.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(resultats, f, ensure_ascii=False, indent=2)

    print(f"✅ Résultats sauvegardés : {output_file}")
    print()

    # Stats finales
    print("=" * 80)
    print("✅ LABO 5 TERMINÉ AVEC SUCCÈS !")
    print("=" * 80)
    print()
    print(f"📊 Résumé :")
    print(f"   - Questions évaluées : {total_questions}")
    print(f"   - Note moyenne : {moyenne_notes:.1f}/5")
    print(f"   - Pertinence : {total_pertinence/total_questions*100:.0f}%")
    print(f"   - Fidélité : {total_fidelite/total_questions*100:.0f}%")
    print(f"   - Précision : {total_precision/total_questions*100:.0f}%")
    print()
    print("📝 Prochaines étapes :")
    print("   - Ajouter les résultats au rendu.md")
    print("   - Labo 6 : RAG avancé avec techniques d'optimisation")
    print()


if __name__ == "__main__":
    main()
