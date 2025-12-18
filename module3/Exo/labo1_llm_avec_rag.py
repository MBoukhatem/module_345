#!/usr/bin/env python3
"""
Labo 1 - Version AVEC RAG (Retrieval-Augmented Generation)
Interroge Ollama avec accès au document source
"""

import requests
import json
import time
from pathlib import Path
from typing import Dict, Any, List

class LLMAvecRAG:
    """LLM avec RAG - Accès aux documents source"""

    def __init__(self, model: str = "llama3.2:3b", base_url: str = "http://localhost:11434"):
        """
        Initialise le LLM avec RAG

        Args:
            model: Nom du modèle Ollama à utiliser
            base_url: URL de base du serveur Ollama
        """
        self.model = model
        self.base_url = base_url
        self.knowledge_base = []

    def is_ollama_running(self) -> bool:
        """Vérifie si Ollama est en cours d'exécution"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except Exception:
            return False

    def load_documents(self, file_path: str) -> bool:
        """
        Charge un document texte dans la base de connaissance

        Args:
            file_path: Chemin vers le fichier à charger

        Returns:
            True si le chargement a réussi
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Découpage simple en paragraphes (chunking basique)
            chunks = self._chunk_text(content)
            self.knowledge_base.extend(chunks)

            print(f"✓ Document chargé : {len(chunks)} segments créés")
            return True

        except Exception as e:
            print(f"❌ Erreur lors du chargement du document : {e}")
            return False

    def _chunk_text(self, text: str, chunk_size: int = 500) -> List[str]:
        """
        Découpe le texte en segments (chunking simple)

        Args:
            text: Texte à découper
            chunk_size: Taille approximative des segments en caractères

        Returns:
            Liste de segments de texte
        """
        # Découpage par paragraphes (séparés par double saut de ligne)
        paragraphs = text.split('\n\n')

        chunks = []
        current_chunk = ""

        for paragraph in paragraphs:
            paragraph = paragraph.strip()
            if not paragraph:
                continue

            # Si l'ajout du paragraphe dépasse la taille, on crée un nouveau chunk
            if len(current_chunk) + len(paragraph) > chunk_size and current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = paragraph
            else:
                if current_chunk:
                    current_chunk += "\n\n" + paragraph
                else:
                    current_chunk = paragraph

        # Ajouter le dernier chunk
        if current_chunk:
            chunks.append(current_chunk.strip())

        return chunks

    def retrieve_relevant_context(self, question: str, top_k: int = 3) -> str:
        """
        Récupère les segments les plus pertinents de la base de connaissance
        (Version simplifiée : recherche par mots-clés)

        Args:
            question: La question posée
            top_k: Nombre de segments à retourner

        Returns:
            Contexte concaténé des segments pertinents
        """
        if not self.knowledge_base:
            return ""

        # Extraction de mots-clés simples de la question
        keywords = set(question.lower().split())
        # Retirer les mots vides courants
        stop_words = {'quelle', 'est', 'le', 'la', 'les', 'un', 'une', 'de', 'et', 'à', 'dans'}
        keywords = keywords - stop_words

        # Calculer un score de pertinence simple pour chaque chunk
        scored_chunks = []
        for chunk in self.knowledge_base:
            chunk_lower = chunk.lower()
            score = sum(1 for keyword in keywords if keyword in chunk_lower)
            scored_chunks.append((score, chunk))

        # Trier par score décroissant
        scored_chunks.sort(reverse=True, key=lambda x: x[0])

        # Prendre les top_k segments
        relevant_chunks = [chunk for score, chunk in scored_chunks[:top_k] if score > 0]

        # Si aucun chunk pertinent, prendre les premiers
        if not relevant_chunks and self.knowledge_base:
            relevant_chunks = self.knowledge_base[:top_k]

        return "\n\n---\n\n".join(relevant_chunks)

    def query(self, question: str) -> Dict[str, Any]:
        """
        Pose une question au LLM avec contexte RAG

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
                "context": None,
                "processing_time": 0
            }

        start_time = time.time()

        try:
            # Récupérer le contexte pertinent
            context = self.retrieve_relevant_context(question)

            if not context:
                return {
                    "success": False,
                    "error": "Aucune base de connaissance chargée. Utilisez load_documents() d'abord.",
                    "response": None,
                    "context": None,
                    "processing_time": time.time() - start_time
                }

            # Préparer le prompt avec contexte RAG
            prompt = f"""Tu es un assistant qui répond aux questions en te basant UNIQUEMENT sur le contexte fourni.

CONTEXTE :
{context}

RÈGLES :
1. Réponds UNIQUEMENT en utilisant les informations du contexte ci-dessus
2. Si l'information n'est pas dans le contexte, dis "Je ne trouve pas cette information dans les documents fournis"
3. Cite les passages pertinents du contexte dans ta réponse
4. Sois précis et factuel

QUESTION : {question}

RÉPONSE :"""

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
                    "context": context,
                    "model": self.model,
                    "processing_time": processing_time,
                    "prompt_tokens": result.get("prompt_eval_count", 0),
                    "response_tokens": result.get("eval_count", 0),
                    "chunks_used": len(context.split("---"))
                }
            else:
                return {
                    "success": False,
                    "error": f"Erreur HTTP {response.status_code}",
                    "response": None,
                    "context": context,
                    "processing_time": time.time() - start_time
                }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "response": None,
                "context": None,
                "processing_time": time.time() - start_time
            }


def main():
    """Fonction principale pour tester le LLM avec RAG"""
    print("=" * 80)
    print("LABO 1 - AVEC RAG (Retrieval-Augmented Generation)")
    print("=" * 80)
    print()

    # Initialiser le LLM avec RAG
    llm = LLMAvecRAG()

    # Vérifier qu'Ollama est en cours d'exécution
    if not llm.is_ollama_running():
        print("❌ Erreur : Ollama n'est pas en cours d'exécution.")
        print("Lancez 'ollama serve' dans un autre terminal d'abord.")
        return

    print("✓ Ollama est en cours d'exécution")
    print(f"✓ Modèle utilisé : {llm.model}")
    print()

    # Charger le document source
    print("Chargement de la base de connaissance...")
    doc_path = "data/source_lion.txt"
    if not llm.load_documents(doc_path):
        print("❌ Impossible de charger le document")
        return

    print()

    # Question à poser
    question = "Quelle est la durée du contrat ?"

    print(f"Question : {question}")
    print()
    print("Interrogation du LLM (avec accès au document via RAG)...")
    print()

    # Obtenir la réponse
    result = llm.query(question)

    if result["success"]:
        print("-" * 80)
        print("CONTEXTE RÉCUPÉRÉ :")
        print("-" * 80)
        print(result["context"][:500] + "..." if len(result["context"]) > 500 else result["context"])
        print()
        print("-" * 80)
        print("RÉPONSE DU LLM AVEC RAG :")
        print("-" * 80)
        print(result["response"])
        print()
        print("-" * 80)
        print(f"Temps de traitement : {result['processing_time']:.2f}s")
        print(f"Tokens prompt : {result['prompt_tokens']}")
        print(f"Tokens réponse : {result['response_tokens']}")
        print(f"Chunks utilisés : {result['chunks_used']}")
        print()

        # Sauvegarder le résultat
        with open("resultats/resultat_avec_rag.json", "w", encoding="utf-8") as f:
            json.dump({
                "question": question,
                "methode": "LLM avec RAG (Retrieval-Augmented Generation)",
                "modele": result["model"],
                "reponse": result["response"],
                "contexte_utilise": result["context"],
                "temps_traitement": result["processing_time"],
                "prompt_tokens": result["prompt_tokens"],
                "response_tokens": result["response_tokens"],
                "chunks_utilises": result["chunks_used"]
            }, f, ensure_ascii=False, indent=2)

        print("✓ Résultat sauvegardé dans : resultats/resultat_avec_rag.json")

    else:
        print(f"❌ Erreur : {result['error']}")


if __name__ == "__main__":
    main()
