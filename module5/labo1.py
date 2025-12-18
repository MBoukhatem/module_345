"""
Laboratoire 1 : Chain-of-Thought (CoT) - Penser avant d'agir
Objectif : Enseigner au LLM à "penser avant d'agir"
"""

import requests
import json

def call_ollama(prompt, model="llama3.2:3b"):
    """
    Appelle le modèle Ollama local
    """
    url = "http://localhost:11434/api/generate"

    data = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data)
    result = response.json()

    return result['response']


def prompt_basique():
    """
    1️⃣ Prompt basique sans instruction de raisonnement
    Question : 2 + 3 × 2 = ?
    """
    print("="*60)
    print("1️⃣  PROMPT BASIQUE (sans instruction de raisonnement)")
    print("="*60)

    prompt = "2 + 3 × 2 = ?"

    print(f"\nQuestion: {prompt}\n")
    print("🔄 Appel au modèle en cours...")

    response = call_ollama(prompt)

    print(f"\nRéponse:\n{response}\n")

    return response


def prompt_ameliore():
    """
    2️⃣ Prompt amélioré avec instruction de raisonnement étape par étape
    """
    print("="*60)
    print("2️⃣  PROMPT AMÉLIORÉ (avec Chain-of-Thought)")
    print("="*60)

    prompt = "2 + 3 × 2 = ?\n\nRaisonne étape par étape avant de donner la réponse finale."

    print(f"\nQuestion: 2 + 3 × 2 = ?")
    print(f"Instruction: Raisonne étape par étape avant de donner la réponse finale.\n")
    print("🔄 Appel au modèle en cours...")

    response = call_ollama(prompt)

    print(f"\nRéponse:\n{response}\n")

    return response


def comparer_reponses(response_basique, response_ameliore):
    """
    3️⃣ Comparaison des deux approches
    """
    print("="*60)
    print("3️⃣  COMPARAISON DES DEUX APPROCHES")
    print("="*60)

    print("\n📊 ANALYSE:")
    print("-" * 60)
    print("\n🔹 Approche basique:")
    print("   - Le modèle donne directement une réponse")
    print(f"   - Longueur de la réponse: {len(response_basique)} caractères")
    print(f"   - Nombre de lignes: {len(response_basique.split(chr(10)))}")

    print("\n🔹 Approche Chain-of-Thought:")
    print("   - Le modèle détaille son raisonnement étape par étape")
    print(f"   - Longueur de la réponse: {len(response_ameliore)} caractères")
    print(f"   - Nombre de lignes: {len(response_ameliore.split(chr(10)))}")

    ratio = len(response_ameliore) / len(response_basique) if len(response_basique) > 0 else 0
    print(f"   - Ratio de verbosité: {ratio:.2f}x plus détaillé")

    print("\n💡 CONCLUSION:")
    print("-" * 60)
    print("L'instruction 'Raisonne étape par étape' déclenche un comportement")
    print("différent chez le LLM qui devient plus transparent et méthodique")
    print("dans son processus de résolution.")
    print()


def main():
    """
    Fonction principale pour exécuter le Labo 1
    """
    print("\n" + "="*60)
    print("🧪 LABORATOIRE 1 : Chain-of-Thought (CoT)")
    print("   Penser avant d'agir")
    print("   Modèle: Llama 3.2 (3B) via Ollama")
    print("="*60 + "\n")

    # Vérifier que le serveur Ollama est accessible
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code != 200:
            print("❌ ERREUR: Le serveur Ollama ne répond pas.")
            print("\nPour le démarrer, utilisez:")
            print("ollama serve")
            return
    except requests.exceptions.ConnectionError:
        print("❌ ERREUR: Impossible de se connecter à Ollama.")
        print("\nPour le démarrer, utilisez:")
        print("ollama serve")
        return

    # Exécuter les deux approches
    response_basique = prompt_basique()
    print("\n")
    response_ameliore = prompt_ameliore()
    print("\n")

    # Comparer les résultats
    comparer_reponses(response_basique, response_ameliore)

    print("="*60)
    print("✅ Labo 1 terminé!")
    print("="*60)


if __name__ == "__main__":
    main()
