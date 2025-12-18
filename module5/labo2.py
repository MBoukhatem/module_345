"""
Laboratoire 2 : ReAct (Reasoning + Acting)
Objectif : Créer une boucle de raisonnement → action → observation → réflexion
"""

import requests
import json
import random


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
        {"condition": "🌨️ Neigeux", "temp": "2°C", "humidity": "90%"},
        {"condition": "🌤️ Partiellement nuageux", "temp": "20°C", "humidity": "55%"},
    ]

    # Sélection déterministe basée sur le nom de la ville
    index = sum(ord(c) for c in city.lower()) % len(weathers)
    weather = weathers[index]

    return f"{weather['condition']}, température {weather['temp']}, humidité {weather['humidity']}"


def get_time_mock():
    """
    Outil simulé pour obtenir l'heure actuelle
    """
    return "14:35:22 (heure de Paris)"


def calculate_mock(expression):
    """
    Outil simulé pour effectuer un calcul
    """
    try:
        result = eval(expression)
        return f"Le résultat de {expression} est {result}"
    except:
        return f"Impossible de calculer {expression}"


def react_agent_simple(question):
    """
    Agent ReAct simplifié (sans LLM) pour démonstration
    """
    print("\n" + "="*70)
    print("🤖 AGENT ReAct - Version Simple (sans LLM)")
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
    elif "heure" in question_lower or "temps" in question_lower:
        print("💡 → Cette question concerne l'heure")
        tool_needed = "time"
        tool_param = None
    elif any(op in question for op in ['+', '-', '*', '/', '×']):
        print("💡 → Cette question est un calcul mathématique")
        tool_needed = "calculator"
        # Extraire l'expression
        tool_param = question.split("?")[0].strip()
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
    elif tool_needed == "time":
        action = "Appeler l'outil heure"
        print(f"⚙️  {action}")
    elif tool_needed == "calculator":
        action = f"Appeler l'outil calculatrice"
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
    elif tool_needed == "time":
        observation = get_time_mock()
        print(f"👁️  Heure actuelle: {observation}")
    elif tool_needed == "calculator":
        observation = calculate_mock(tool_param)
        print(f"👁️  {observation}")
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

    return reflection


def react_agent_with_llm(question):
    """
    Agent ReAct avec LLM pour générer les réponses
    """
    print("\n" + "="*70)
    print("🤖 AGENT ReAct - Version avec LLM (Ollama)")
    print("="*70)
    print(f"\n❓ Question posée: \"{question}\"\n")

    # 1️⃣ RAISONNEMENT (Thought) - avec LLM
    print("─" * 70)
    print("1️⃣  RAISONNEMENT (Thought) - LLM analyse la question")
    print("─" * 70)

    reasoning_prompt = f"""Tu es un assistant qui doit analyser une question et décider quelle action entreprendre.

Question : {question}

Analyse cette question et réponds en 2-3 lignes :
1. Quel est le sujet de la question ?
2. Quel outil faut-il utiliser (météo, heure, calculatrice, ou aucun) ?

Sois concis et direct."""

    print("🔄 Appel au LLM pour le raisonnement...")
    reasoning = call_ollama(reasoning_prompt)
    print(f"💭 {reasoning}\n")

    # Détection simple de l'outil nécessaire
    reasoning_lower = reasoning.lower()
    question_lower = question.lower()

    if "météo" in question_lower or "weather" in reasoning_lower or "temps" in question_lower:
        tool_needed = "weather"
        city = "Paris"
        for word in question.split():
            if word[0].isupper() and len(word) > 3:
                city = word.rstrip("?.,!")
        tool_param = city
    elif "heure" in question_lower or "time" in reasoning_lower:
        tool_needed = "time"
        tool_param = None
    elif any(op in question for op in ['+', '-', '*', '/', '×', 'calcul']):
        tool_needed = "calculator"
        tool_param = question.split("?")[0].strip()
    else:
        tool_needed = None
        tool_param = None

    # 2️⃣ ACTION (Act)
    print("─" * 70)
    print("2️⃣  ACTION (Act)")
    print("─" * 70)

    if tool_needed == "weather":
        action = f"Appeler l'outil météo pour {tool_param}"
        print(f"⚙️  {action}")
    elif tool_needed == "time":
        action = "Appeler l'outil heure"
        print(f"⚙️  {action}")
    elif tool_needed == "calculator":
        action = "Appeler l'outil calculatrice"
        print(f"⚙️  {action}")
    else:
        action = "Répondre directement via le LLM"
        print(f"⚙️  {action}")

    # 3️⃣ OBSERVATION (Observe)
    print("\n" + "─" * 70)
    print("3️⃣  OBSERVATION (Observe)")
    print("─" * 70)

    if tool_needed == "weather":
        observation = get_weather_mock(tool_param)
        print(f"👁️  Météo à {tool_param}: {observation}")
    elif tool_needed == "time":
        observation = get_time_mock()
        print(f"👁️  Heure actuelle: {observation}")
    elif tool_needed == "calculator":
        observation = calculate_mock(tool_param)
        print(f"👁️  {observation}")
    else:
        observation = "Réponse directe du LLM"
        print(f"👁️  {observation}")

    # 4️⃣ RÉFLEXION (Reflect) - avec LLM
    print("\n" + "─" * 70)
    print("4️⃣  RÉFLEXION (Reflect) - LLM formule la réponse finale")
    print("─" * 70)

    if tool_needed:
        reflection_prompt = f"""Question de l'utilisateur : {question}

Observation obtenue : {observation}

Formule une réponse complète et naturelle en 1-2 phrases pour répondre à la question de l'utilisateur."""

        print("🔄 Appel au LLM pour la réflexion finale...")
        reflection = call_ollama(reflection_prompt)
    else:
        reflection_prompt = f"""Question : {question}

Réponds à cette question de manière concise en 1-2 phrases."""
        print("🔄 Appel au LLM pour la réponse...")
        reflection = call_ollama(reflection_prompt)

    print(f"🔍 {reflection}")

    print("\n" + "="*70)
    print("✅ Cycle ReAct terminé")
    print("="*70 + "\n")

    return reflection


def main():
    """
    Fonction principale pour exécuter le Labo 2
    """
    print("\n" + "="*70)
    print("🧪 LABORATOIRE 2 : ReAct (Reasoning + Acting)")
    print("   Boucle : Raisonnement → Action → Observation → Réflexion")
    print("="*70 + "\n")

    # Vérifier que le serveur Ollama est accessible
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code != 200:
            print("⚠️  ATTENTION: Le serveur Ollama ne répond pas.")
            print("   Exécution en mode simplifié (sans LLM)\n")
            use_llm = False
        else:
            use_llm = True
    except requests.exceptions.ConnectionError:
        print("⚠️  ATTENTION: Impossible de se connecter à Ollama.")
        print("   Exécution en mode simplifié (sans LLM)\n")
        use_llm = False

    # Exemples de questions à tester
    questions = [
        "Quelle est la météo à Paris ?",
        "Quelle heure est-il ?",
        "Combien font 15 × 7 ?",
    ]

    print("📝 Questions à tester:")
    for i, q in enumerate(questions, 1):
        print(f"   {i}. {q}")
    print()

    # Test 1: Version simple (sans LLM)
    print("\n" + "🔬" * 35)
    print("TEST 1 : Agent ReAct Simple (règles prédéfinies)")
    print("🔬" * 35)

    for question in questions:
        react_agent_simple(question)
        input("Appuyez sur Entrée pour continuer...\n")

    # Test 2: Version avec LLM (si disponible)
    if use_llm:
        print("\n" + "🔬" * 35)
        print("TEST 2 : Agent ReAct avec LLM (Ollama)")
        print("🔬" * 35)

        for question in questions:
            react_agent_with_llm(question)
            input("Appuyez sur Entrée pour continuer...\n")

    print("="*70)
    print("✅ Labo 2 terminé!")
    print("="*70)


if __name__ == "__main__":
    main()
