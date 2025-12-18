"""
Labo 1 - Comprendre le Function Calling

Objectif : Comprendre le principe des outils et l'appel de fonctions par un LLM.
"""

def get_weather(city):
    """
    Fonction simulant un appel à une API météo

    Args:
        city (str): Le nom de la ville

    Returns:
        str: La température dans la ville
    """
    return f"Il fait 23°C à {city}"


def main():
    # Simulation d'une interaction avec un agent LLM

    # Étape 1: L'utilisateur pose une question
    user_prompt = "Quelle est la météo à Paris ?"
    print(f"Utilisateur : {user_prompt}")
    print()

    # Étape 2: L'agent LLM analyse la demande et décide d'appeler la fonction
    print("Agent (analyse) : L'utilisateur demande la météo, je vais appeler la fonction get_weather()")
    print()

    # Étape 3: L'agent appelle la fonction avec le paramètre approprié
    city = "Paris"
    result = get_weather(city)
    print(f"Agent (appel fonction) : get_weather('{city}') -> '{result}'")
    print()

    # Étape 4: L'agent génère la réponse finale pour l'utilisateur
    final_response = result
    print(f"Agent (réponse) : {final_response}")


if __name__ == "__main__":
    main()
