"""
Laboratoire 2 : ReAct (Reasoning + Acting) - Version automatique
Objectif : Créer une boucle de raisonnement → action → observation → réflexion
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


def get_weather_mock(city):
    """
    Outil simulé pour obtenir la météo d'une ville
    """
    weathers = [
        {"condition": "☀️ Ensoleillé", "temp": "22°C", "humidity": "45%"},
        {"condition": "🌧️ Pluvieux", "temp": "15°C", "humidity": "80%"},
        {"condition": "⛅ Nuageux", "temp": "18°C", "humidity": "60%"},
    ]

    # Sélection déterministe basée sur le nom de la ville
    index = sum(ord(c) for c in city.lower()) % len(weathers)
    weather = weathers[index]

    return f"{weather['condition']}, température {weather['temp']}, humidité {weather['humidity']}"


def react_agent_simple(question):
    """
    Agent ReAct simplifié (sans LLM) pour démonstration
    """
    print("\n" + "="*70)
    print("🤖 AGENT ReAct - Boucle complète")
    print("="*70)
    print(f"\n❓ Question posée: \"{question}\"\n")

    # 1️⃣ RAISONNEMENT (Thought)
    print("─" * 70)
    print("1️⃣  RAISONNEMENT (Thought)")
    print("─" * 70)
    reasoning = f"Je dois analyser la question : '{question}'"
    print(f"💭 {reasoning}")

    # Détection du type de question
    question_lower = question.lower()

    if "météo" in question_lower or "temps" in question_lower:
        print("💡 → Cette question concerne la météo")
        tool_needed = "weather"
        city = "Paris"  # Par défaut
        for word in question.split():
            if word[0].isupper() and len(word) > 3:
                city = word.rstrip("?.,!")
        tool_param = city
    else:
        print("💡 → Cette question peut être répondue directement")
        tool_needed = None
        tool_param = None

    # 2️⃣ ACTION (Act)
    print("\n" + "─" * 70)
    print("2️⃣  ACTION (Act)")
    print("─" * 70)

    if tool_needed == "weather":
        action = f"Appeler l'outil météo pour la ville : {tool_param}"
        print(f"⚙️  {action}")
    else:
        action = "Répondre directement sans outil"
        print(f"⚙️  {action}")

    # 3️⃣ OBSERVATION (Observe)
    print("\n" + "─" * 70)
    print("3️⃣  OBSERVATION (Observe)")
    print("─" * 70)

    if tool_needed == "weather":
        observation = get_weather_mock(tool_param)
        print(f"👁️  Météo à {tool_param}: {observation}")
    else:
        observation = "Aucune observation nécessaire"
        print(f"👁️  {observation}")

    # 4️⃣ RÉFLEXION (Reflect)
    print("\n" + "─" * 70)
    print("4️⃣  RÉFLEXION (Reflect)")
    print("─" * 70)

    if tool_needed:
        reflection = f"Conclusion : {observation}"
    else:
        reflection = "La question ne nécessitait pas d'outil externe"

    print(f"🔍 {reflection}")

    print("\n" + "="*70)
    print("✅ Cycle ReAct terminé")
    print("="*70 + "\n")

    return {
        "question": question,
        "reasoning": reasoning,
        "action": action,
        "observation": observation,
        "reflection": reflection
    }


def main():
    """
    Fonction principale pour exécuter le Labo 2
    """
    print("\n" + "="*70)
    print("🧪 LABORATOIRE 2 : ReAct (Reasoning + Acting)")
    print("   Boucle : Raisonnement → Action → Observation → Réflexion")
    print("="*70 + "\n")

    # Question de test
    question = "Quelle est la météo à Paris ?"

    # Exécuter l'agent ReAct
    result = react_agent_simple(question)

    print("\n📋 RÉSUMÉ DES 4 ÉTAPES:")
    print("─" * 70)
    print(f"1️⃣  Raisonnement: {result['reasoning']}")
    print(f"2️⃣  Action:       {result['action']}")
    print(f"3️⃣  Observation:  {result['observation']}")
    print(f"4️⃣  Réflexion:    {result['reflection']}")
    print("─" * 70)

    print("\n✅ Labo 2 terminé!")


if __name__ == "__main__":
    main()
