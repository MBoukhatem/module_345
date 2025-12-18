#!/usr/bin/env python3
"""
Labo 1 - Introduction au RAG : Recherche + Génération
Script principal pour exécuter les deux expériences et comparer les résultats
"""

import json
import os
from pathlib import Path
from labo1_llm_sans_rag import LLMPur
from labo1_llm_avec_rag import LLMAvecRAG

def create_directories():
    """Crée les répertoires nécessaires"""
    Path("resultats").mkdir(exist_ok=True)
    print("✓ Répertoires créés")

def run_experiment():
    """Exécute l'expérience complète"""
    print("=" * 80)
    print("LABO 1 - INTRODUCTION AU RAG")
    print("Comparaison LLM Pur vs LLM avec RAG")
    print("=" * 80)
    print()

    # Créer les répertoires
    create_directories()

    # Question à poser (hors contexte comme l'exemple du labo)
    question = "Quelle est la durée du contrat ?"

    print(f"Question posée : {question}")
    print()

    # ==========================================
    # PARTIE 1 : LLM SANS RAG
    # ==========================================
    print("\n" + "=" * 80)
    print("PARTIE 1 : LLM PUR (SANS RAG)")
    print("=" * 80)
    print()

    llm_pur = LLMPur()

    if not llm_pur.is_ollama_running():
        print("❌ Erreur : Ollama n'est pas en cours d'exécution.")
        print("Lancez 'ollama serve' dans un autre terminal d'abord.")
        return

    print("Interrogation du LLM sans accès aux documents...")
    result_sans_rag = llm_pur.query(question)

    if result_sans_rag["success"]:
        print("\n" + "-" * 80)
        print("RÉPONSE SANS RAG :")
        print("-" * 80)
        print(result_sans_rag["response"])
        print("-" * 80)
        print(f"⏱️  Temps : {result_sans_rag['processing_time']:.2f}s")
        print(f"📊 Tokens : {result_sans_rag['response_tokens']}")
        print()
    else:
        print(f"❌ Erreur : {result_sans_rag['error']}")
        return

    # ==========================================
    # PARTIE 2 : LLM AVEC RAG
    # ==========================================
    print("\n" + "=" * 80)
    print("PARTIE 2 : LLM AVEC RAG (Retrieval-Augmented Generation)")
    print("=" * 80)
    print()

    llm_avec_rag = LLMAvecRAG()

    print("Chargement de la base de connaissance...")
    if not llm_avec_rag.load_documents("data/source_lion.txt"):
        print("❌ Impossible de charger le document")
        return

    print("\nInterrogation du LLM avec accès aux documents...")
    result_avec_rag = llm_avec_rag.query(question)

    if result_avec_rag["success"]:
        print("\n" + "-" * 80)
        print("CONTEXTE RÉCUPÉRÉ (extrait) :")
        print("-" * 80)
        context_preview = result_avec_rag["context"][:300] + "..." if len(result_avec_rag["context"]) > 300 else result_avec_rag["context"]
        print(context_preview)
        print()
        print("-" * 80)
        print("RÉPONSE AVEC RAG :")
        print("-" * 80)
        print(result_avec_rag["response"])
        print("-" * 80)
        print(f"⏱️  Temps : {result_avec_rag['processing_time']:.2f}s")
        print(f"📊 Tokens : {result_avec_rag['response_tokens']}")
        print(f"📄 Chunks : {result_avec_rag['chunks_used']}")
        print()
    else:
        print(f"❌ Erreur : {result_avec_rag['error']}")
        return

    # ==========================================
    # PARTIE 3 : COMPARAISON
    # ==========================================
    print("\n" + "=" * 80)
    print("COMPARAISON DES RÉSULTATS")
    print("=" * 80)
    print()

    # Sauvegarder les résultats individuels
    with open("resultats/resultat_sans_rag.json", "w", encoding="utf-8") as f:
        json.dump({
            "question": question,
            "methode": "LLM Pur (Sans RAG)",
            "modele": result_sans_rag["model"],
            "reponse": result_sans_rag["response"],
            "temps_traitement": result_sans_rag["processing_time"],
            "response_tokens": result_sans_rag["response_tokens"]
        }, f, ensure_ascii=False, indent=2)

    with open("resultats/resultat_avec_rag.json", "w", encoding="utf-8") as f:
        json.dump({
            "question": question,
            "methode": "LLM avec RAG",
            "modele": result_avec_rag["model"],
            "reponse": result_avec_rag["response"],
            "contexte_utilise": result_avec_rag["context"],
            "temps_traitement": result_avec_rag["processing_time"],
            "response_tokens": result_avec_rag["response_tokens"],
            "chunks_utilises": result_avec_rag["chunks_used"]
        }, f, ensure_ascii=False, indent=2)

    # Créer un rapport de comparaison
    comparaison = {
        "question": question,
        "date_experience": "2025-12-17",
        "modele_utilise": result_sans_rag["model"],
        "resultats": {
            "sans_rag": {
                "reponse": result_sans_rag["response"],
                "temps": result_sans_rag["processing_time"],
                "tokens": result_sans_rag["response_tokens"]
            },
            "avec_rag": {
                "reponse": result_avec_rag["response"],
                "temps": result_avec_rag["processing_time"],
                "tokens": result_avec_rag["response_tokens"],
                "chunks": result_avec_rag["chunks_used"]
            }
        },
        "analyse": {
            "difference_temps": result_avec_rag["processing_time"] - result_sans_rag["processing_time"],
            "difference_tokens": result_avec_rag["response_tokens"] - result_sans_rag["response_tokens"]
        }
    }

    with open("resultats/comparaison.json", "w", encoding="utf-8") as f:
        json.dump(comparaison, f, ensure_ascii=False, indent=2)

    # Afficher le tableau comparatif
    print("┌" + "─" * 78 + "┐")
    print("│" + " " * 30 + "TABLEAU COMPARATIF" + " " * 30 + "│")
    print("├" + "─" * 38 + "┬" + "─" * 39 + "┤")
    print("│ Critère                              │ Sans RAG vs Avec RAG                  │")
    print("├" + "─" * 38 + "┼" + "─" * 39 + "┤")
    print(f"│ Temps de traitement                  │ {result_sans_rag['processing_time']:.2f}s vs {result_avec_rag['processing_time']:.2f}s" + " " * (39 - len(f"{result_sans_rag['processing_time']:.2f}s vs {result_avec_rag['processing_time']:.2f}s")) + "│")
    print(f"│ Tokens générés                       │ {result_sans_rag['response_tokens']} vs {result_avec_rag['response_tokens']}" + " " * (39 - len(f"{result_sans_rag['response_tokens']} vs {result_avec_rag['response_tokens']}")) + "│")
    print(f"│ Chunks de contexte                   │ 0 vs {result_avec_rag['chunks_used']}" + " " * (39 - len(f"0 vs {result_avec_rag['chunks_used']}")) + "│")
    print(f"│ Longueur réponse (caractères)        │ {len(result_sans_rag['response'])} vs {len(result_avec_rag['response'])}" + " " * (39 - len(f"{len(result_sans_rag['response'])} vs {len(result_avec_rag['response'])}")) + "│")
    print("└" + "─" * 38 + "┴" + "─" * 39 + "┘")
    print()

    print("✅ Expérience terminée avec succès !")
    print()
    print("📁 Fichiers générés :")
    print("   - resultats/resultat_sans_rag.json")
    print("   - resultats/resultat_avec_rag.json")
    print("   - resultats/comparaison.json")
    print()
    print("📝 Utilisez ces résultats pour rédiger votre rapport !")
    print()


if __name__ == "__main__":
    run_experiment()
