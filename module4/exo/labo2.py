"""
Labo 2 - Connecter une vraie API

Objectif : Intégrer une API réelle (OpenWeather).
"""

import requests
import os
import json
from dotenv import load_dotenv

# Charger les variables d'environnement depuis le fichier .env
load_dotenv()


def get_weather(city):
    """
    Appelle l'API OpenWeather pour obtenir la météo réelle d'une ville

    Args:
        city (str): Le nom de la ville

    Returns:
        str: La description météo et la température
    """
    API_KEY = os.getenv("OPENWEATHER_KEY")

    if not API_KEY:
        return "⚠️ Erreur : La clé API OPENWEATHER_KEY n'est pas définie. Veuillez définir la variable d'environnement."

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=fr"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Lève une exception si erreur HTTP
        data = response.json()

        # Afficher la structure JSON pour analyse
        print("\n📊 Structure JSON de la réponse API :")
        print("=" * 50)
        print(json.dumps(data, indent=2, ensure_ascii=False))
        print("=" * 50)
        print()

        # Extraire les informations pertinentes
        description = data['weather'][0]['description']
        temperature = data['main']['temp']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']

        return f"{description} et {temperature}°C à {city} (ressenti : {feels_like}°C, humidité : {humidity}%)"

    except requests.exceptions.RequestException as e:
        return f"❌ Erreur lors de l'appel API : {e}"
    except KeyError as e:
        return f"❌ Erreur dans la structure de la réponse : clé {e} manquante"


def main():
    print("🌤️  Labo 2 - Connexion à une API réelle (OpenWeather)")
    print("=" * 60)
    print()

    # Test avec différentes villes
    cities = ["Paris", "Lyon", "Marseille"]

    for city in cities:
        print(f"🔍 Requête pour : {city}")
        result = get_weather(city)
        print(f"✅ Résultat : {result}")
        print()

        # Afficher uniquement la structure JSON pour la première ville
        if city == cities[0]:
            break  # Éviter de surcharger l'API


if __name__ == "__main__":
    main()
