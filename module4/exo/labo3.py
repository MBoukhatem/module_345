"""
Labo 3 - Agent à décision dynamique (plusieurs outils)

Objectif : Donner au LLM la capacité de choisir l'outil selon la requête.
"""

import json
from datetime import datetime
import pytz


# ========== DÉFINITION DES OUTILS ==========

def get_weather(city):
    """
    Obtenir la météo d'une ville (simulation)

    Args:
        city (str): Nom de la ville

    Returns:
        str: Information météo
    """
    # Simulation de données météo
    weather_data = {
        "Paris": "ciel dégagé, 23°C",
        "Lyon": "nuageux, 18°C",
        "Marseille": "ensoleillé, 27°C",
        "Toulouse": "pluie légère, 16°C",
        "Nice": "ensoleillé, 25°C"
    }

    result = weather_data.get(city, f"légèrement nuageux, 20°C")
    return f"Météo à {city} : {result}"


def get_news(topic):
    """
    Lire les actualités sur un sujet

    Args:
        topic (str): Sujet des actualités

    Returns:
        str: Résumé des actualités
    """
    # Simulation de données d'actualités
    news_data = {
        "technologie": "Nouvelle avancée en IA : Les agents autonomes deviennent plus performants",
        "sport": "Coupe du monde : La France remporte son match de qualification",
        "politique": "Sommet européen : Accord trouvé sur le climat",
        "économie": "Les marchés en hausse suite aux annonces de la banque centrale",
        "science": "Découverte majeure en physique quantique"
    }

    topic_lower = topic.lower()
    result = news_data.get(topic_lower, f"Dernières actualités sur {topic}")
    return f"📰 Actualité {topic} : {result}"


def get_time(city):
    """
    Obtenir l'heure locale d'une ville

    Args:
        city (str): Nom de la ville

    Returns:
        str: Heure locale
    """
    # Mapping des villes vers leurs fuseaux horaires
    timezones = {
        "Paris": "Europe/Paris",
        "Lyon": "Europe/Paris",
        "Marseille": "Europe/Paris",
        "Londres": "Europe/London",
        "New York": "America/New_York",
        "Tokyo": "Asia/Tokyo",
        "Sydney": "Australia/Sydney"
    }

    timezone = timezones.get(city, "Europe/Paris")
    tz = pytz.timezone(timezone)
    local_time = datetime.now(tz)

    return f"🕐 Heure à {city} : {local_time.strftime('%H:%M:%S')}"


# ========== CONFIGURATION DES OUTILS ==========

tools = [
    {
        "name": "get_weather",
        "description": "Obtenir la météo d'une ville",
        "parameters": ["city"],
        "function": get_weather
    },
    {
        "name": "get_news",
        "description": "Lire les actualités sur un sujet spécifique",
        "parameters": ["topic"],
        "function": get_news
    },
    {
        "name": "get_time",
        "description": "Obtenir l'heure locale d'une ville",
        "parameters": ["city"],
        "function": get_time
    }
]


# ========== AGENT DE DÉCISION ==========

def analyze_query(user_query):
    """
    Analyse la requête utilisateur et choisit l'outil approprié

    Args:
        user_query (str): Question de l'utilisateur

    Returns:
        dict: Outil sélectionné et paramètres extraits
    """
    query_lower = user_query.lower()

    # Règles de décision simples (dans un vrai système, on utiliserait un LLM)

    # Détection pour la météo
    if any(word in query_lower for word in ["météo", "temps", "température", "climat", "weather"]):
        # Extraction de la ville
        for city in ["paris", "lyon", "marseille", "toulouse", "nice"]:
            if city in query_lower:
                return {
                    "tool": "get_weather",
                    "parameters": {"city": city.capitalize()},
                    "confidence": "haute"
                }
        return {
            "tool": "get_weather",
            "parameters": {"city": "Paris"},
            "confidence": "moyenne"
        }

    # Détection pour les actualités
    elif any(word in query_lower for word in ["actualité", "news", "info", "journal"]):
        # Extraction du sujet
        topics = ["technologie", "sport", "politique", "économie", "science"]
        for topic in topics:
            if topic in query_lower:
                return {
                    "tool": "get_news",
                    "parameters": {"topic": topic},
                    "confidence": "haute"
                }
        return {
            "tool": "get_news",
            "parameters": {"topic": "général"},
            "confidence": "moyenne"
        }

    # Détection pour l'heure
    elif any(word in query_lower for word in ["heure", "time", "quelle heure", "horloge"]):
        # Extraction de la ville
        cities = ["paris", "lyon", "marseille", "londres", "new york", "tokyo", "sydney"]
        for city in cities:
            if city in query_lower:
                return {
                    "tool": "get_time",
                    "parameters": {"city": city.capitalize()},
                    "confidence": "haute"
                }
        return {
            "tool": "get_time",
            "parameters": {"city": "Paris"},
            "confidence": "moyenne"
        }

    # Aucun outil détecté
    else:
        return {
            "tool": None,
            "parameters": {},
            "confidence": "aucune"
        }


def execute_tool(tool_name, parameters):
    """
    Exécute l'outil sélectionné avec les paramètres fournis

    Args:
        tool_name (str): Nom de l'outil
        parameters (dict): Paramètres pour l'outil

    Returns:
        str: Résultat de l'exécution
    """
    for tool in tools:
        if tool["name"] == tool_name:
            # Extraire les paramètres dans l'ordre attendu
            args = [parameters.get(param) for param in tool["parameters"]]
            return tool["function"](*args)

    return "❌ Outil non trouvé"


def agent_process_query(user_query):
    """
    Processus complet de l'agent : analyse, sélection et exécution

    Args:
        user_query (str): Question de l'utilisateur

    Returns:
        str: Réponse finale
    """
    print(f"\n{'='*70}")
    print(f"📥 REQUÊTE UTILISATEUR : {user_query}")
    print(f"{'='*70}")

    # Étape 1 : Analyse de la requête
    print("\n🔍 Étape 1 : Analyse de la requête...")
    decision = analyze_query(user_query)

    print(f"\n📊 Décision de l'agent :")
    print(f"  ├─ Outil sélectionné : {decision['tool']}")
    print(f"  ├─ Paramètres extraits : {decision['parameters']}")
    print(f"  └─ Confiance : {decision['confidence']}")

    if decision['tool'] is None:
        print("\n❌ Aucun outil approprié trouvé.")
        return "Désolé, je ne comprends pas votre demande."

    # Étape 2 : Exécution de l'outil
    print(f"\n⚙️  Étape 2 : Exécution de l'outil '{decision['tool']}'...")
    result = execute_tool(decision['tool'], decision['parameters'])

    # Étape 3 : Réponse finale
    print(f"\n✅ RÉSULTAT :")
    print(f"  {result}")

    return result


# ========== PROGRAMME PRINCIPAL ==========

def main():
    print("🤖 Labo 3 - Agent à décision dynamique")
    print("="*70)
    print("\n📋 Outils disponibles :")
    for i, tool in enumerate(tools, 1):
        print(f"  {i}. {tool['name']:15} - {tool['description']}")

    print("\n" + "="*70)
    print("🧪 TEST DE L'AGENT AVEC DIFFÉRENTES REQUÊTES")
    print("="*70)

    # Liste de requêtes test
    test_queries = [
        "Quelle est la météo à Paris ?",
        "Donne-moi les actualités sur la technologie",
        "Quelle heure est-il à Tokyo ?",
        "Quel temps fait-il à Marseille ?",
        "Les dernières news en sport",
        "L'heure à New York s'il te plaît"
    ]

    # Traiter chaque requête
    for query in test_queries:
        agent_process_query(query)
        print("\n" + "-"*70 + "\n")

    print("\n" + "="*70)
    print("✅ Démonstration terminée - L'agent a choisi automatiquement")
    print("   l'outil approprié pour chaque requête !")
    print("="*70)


if __name__ == "__main__":
    main()
