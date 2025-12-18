#!/usr/bin/env python3
"""
Labo 1 - Version SANS RAG (LLM Pur)
Interroge Ollama sans accès au document source
"""

import requests
import json
import time
from typing import Dict, Any

class LLMPur:
    """LLM Pur sans accès à des documents (pas de RAG)"""

    def __init__(self, model: str = "llama3.2:3b", base_url: str = "http://localhost:11434"):
        """
        Initialise le LLM pur

        Args:
            model: Nom du modèle Ollama à utiliser
            base_url: URL de base du serveur Ollama
        """
        self.model = model
        self.base_url = base_url

    def is_ollama_running(self) -> bool:
        """Vérifie si Ollama est en cours d'exécution"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except Exception:
            return False

    def query(self, question: str) -> Dict[str, Any]:
        """
        Pose une question au LLM sans contexte additionnel

        Args:
            question: La question à poser

        Returns:
            Dictionnaire contenant la réponse et les métadonnées
        """
        if not self.is_ollama_running():
            return {
                "success": False,
                "error": "Ollama n'est pas en cours d'exécution. Lancez 'ollama serve' d'abord.",
                "response": None,
                "processing_time": 0
            }

        start_time = time.time()

        try:
            # Préparer le prompt sans contexte
            prompt = f"""Tu es un assistant qui répond aux questions en utilisant uniquement tes connaissances internes.

Question : {question}

Réponds de manière concise et précise. Si tu n'es pas sûr, indique ton degré d'incertitude."""

            # Appeler l'API Ollama
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                answer = result.get("response", "")

                processing_time = time.time() - start_time

                return {
                    "success": True,
                    "response": answer,
                    "model": self.model,
                    "processing_time": processing_time,
                    "prompt_tokens": result.get("prompt_eval_count", 0),
                    "response_tokens": result.get("eval_count", 0)
                }
            else:
                return {
                    "success": False,
                    "error": f"Erreur HTTP {response.status_code}",
                    "response": None,
                    "processing_time": time.time() - start_time
                }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "response": None,
                "processing_time": time.time() - start_time
            }


def main():
    """Fonction principale pour tester le LLM pur"""
    print("=" * 80)
    print("LABO 1 - SANS RAG (LLM PUR)")
    print("=" * 80)
    print()

    # Initialiser le LLM
    llm = LLMPur()

    # Vérifier qu'Ollama est en cours d'exécution
    if not llm.is_ollama_running():
        print("❌ Erreur : Ollama n'est pas en cours d'exécution.")
        print("Lancez 'ollama serve' dans un autre terminal d'abord.")
        return

    print("✓ Ollama est en cours d'exécution")
    print(f"✓ Modèle utilisé : {llm.model}")
    print()

    # Question à poser
    question = "Quelle est l'œuvre principale de Rûmî et combien de volumes contient-elle ?"

    print(f"Question : {question}")
    print()
    print("Interrogation du LLM (sans accès au document)...")
    print()

    # Obtenir la réponse
    result = llm.query(question)

    if result["success"]:
        print("-" * 80)
        print("RÉPONSE DU LLM PUR :")
        print("-" * 80)
        print(result["response"])
        print()
        print("-" * 80)
        print(f"Temps de traitement : {result['processing_time']:.2f}s")
        print(f"Tokens prompt : {result['prompt_tokens']}")
        print(f"Tokens réponse : {result['response_tokens']}")
        print()

        # Sauvegarder le résultat
        with open("resultats/resultat_sans_rag.json", "w", encoding="utf-8") as f:
            json.dump({
                "question": question,
                "methode": "LLM Pur (Sans RAG)",
                "modele": result["model"],
                "reponse": result["response"],
                "temps_traitement": result["processing_time"],
                "prompt_tokens": result["prompt_tokens"],
                "response_tokens": result["response_tokens"]
            }, f, ensure_ascii=False, indent=2)

        print("✓ Résultat sauvegardé dans : resultats/resultat_sans_rag.json")

    else:
        print(f"❌ Erreur : {result['error']}")


if __name__ == "__main__":
    main()
