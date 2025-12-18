MODULE 4 — LES AGENTS UTILISATEURS D’OUTILS 

 Date limite de rendu : Dimanche 23 h 59 

 Objectif général : 

 Apprendre à connecter un agent à des outils réels (APIs, fonctions, scripts) et à le rendre capable de choisir dynamiquement l’action appropriée, produire des sorties structurées (JSON) et gérer les erreurs avec fiabilité. 

 

 

Plan du module 

Partie 
	

Intitulé 
	

Durée estimée 

4.1 
	

Concept d’utilisation d’outils 
	

30 min 

4.2 
	

Intégration d’APIs 
	

1 h 

4.3 
	

Prise de décision dynamique 
	

1 h 

4.4 
	

Sorties structurées (JSON) 
	

1 h 

4.5 
	

Gestion d’erreurs et fallback 
	

1 h 

Total estimé 
	

4 à 5 h 
	

 

 

 

 LABS PRATIQUES 

 

 

Labo 1 — Comprendre le Function Calling 

 Objectif : Comprendre le principe des outils et l’appel de fonctions par un LLM. 

Étapes 

Crée une fonction Python : 

def get_weather(city): 
    return f"Il fait 23°C à {city}" 
  

⃣ Simule un prompt : 

Utilisateur : Quelle est la météo à Paris ? 
  

⃣ L’agent décide → appelle la fonction → renvoie la phrase finale. 

 Livrable : capture d’écran du script et de la sortie « Il fait 23 °C à Paris ». 

 

 

 Labo 2 — Connecter une vraie API 

 Objectif : Intégrer une API réelle (OpenWeather, Calendar, News). 

Exemple météo (Python) 

import requests, os 
API_KEY = os.getenv("OPENWEATHER_KEY") 
def get_weather(city): 
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=fr" 
    data = requests.get(url).json() 
    return f"{data['weather'][0]['description']} et {data['main']['temp']}°C à {city}" 
  

Puis : 

print(get_weather("Paris")) 
  

 Livrable : résultat API réel + code + court paragraphe expliquant la structure JSON. 

 

 

Labo 3 — Agent à décision dynamique (plusieurs outils) 

 Objectif : Donner au LLM la capacité de choisir l’outil selon la requête. 

Étapes 

⃣ Créer 3 fonctions : 

def get_weather(city): ... 
def get_news(topic): ... 
def get_time(city): ... 
  

Fournir la liste au LLM : 

tools = [ 
  {"name": "get_weather", "description": "Obtenir la météo"}, 
  {"name": "get_news", "description": "Lire les actualités"}, 
  {"name": "get_time", "description": "Heure locale"} 
] 
  

Utiliser function_call="auto" (OpenAI) ou ToolNode (LangGraph). 

 Livrable : capture montrant l’agent choisissant automatiquement la bonne fonction. 

 

 

 Labo 4 — Sorties structurées JSON 

🎯 Objectif : Contraindre le LLM à produire une réponse exploitable par un système. 

Étapes 

1️⃣ Définir un schéma attendu : 

{ 
  "task": "send_email", 
  "recipient": "marie@exemple.com", 
  "message": "Rappel de réunion", 
  "time": "2025-10-10T09:00:00" 
} 
  

2️⃣ Dans le prompt : 

Réponds uniquement en JSON au format : 
{ "task": ..., "recipient": ..., ... } 
  

3️⃣ Valider le JSON : 

import json 
try: 
    data = json.loads(response) 
except json.JSONDecodeError: 
    print("⚠️ JSON invalide, correction nécessaire.") 
  

 Livrable : capture du JSON valide et validation réussie. 

 

 

🚨 Labo 5 — Gestion d’erreurs et stratégies de repli 

🎯 Objectif : Rendre l’agent résilient et fiable. 

Étapes 

1️⃣ Simuler une erreur API (clé invalide ou timeout). 

 2️⃣ Ajouter une stratégie de retry : 

from tenacity import retry, stop_after_attempt, wait_fixed 
 
@retry(stop=stop_after_attempt(3), wait=wait_fixed(2)) 
def get_weather(city): 
    # Simuler échec 
    raise Exception("Erreur API") 
  

3️⃣ Ajouter un fallback : 

def fallback_weather(city): 
    return f"Impossible d'obtenir la météo, réessaie plus tard." 
 
try: 
    res = get_weather("Paris") 
except Exception: 
    res = fallback_weather("Paris") 
  

 Livrable : logs montrant retry + fallback + message utilisateur clair. 

 

 

Format de rendu 

Élément 
	

Description 

Code GitHub / dossier compressé 
	

Tous les labs + fichiers JSON / API Keys (masquées) 

PDF (5–8 pages) 
	

Résumé des 5 labs + captures d’écran + commentaires 

Nom du rendu 
	

Module4_NomPrenom.pdf 

Date limite 
	

Dimanche 23 h 59 

 

 

 Grille d’évaluation (sur 20 pts) 

Critère 
	

Points 

Compréhension du concept d’outils / function calling 
	

2 

Intégration d’une API réelle 
	

4 

Décision dynamique entre plusieurs outils 
	

4 

Sortie structurée (JSON valide) 
	

3 

Gestion d’erreurs et fallback 
	

3 

Qualité du code et clarté du rendu (PDF + captures) 
	

3 

Bonus (+1) 
	

Interface Streamlit ou API REST exposée 

 

 

 Synthèse — À retenir 

Concept 
	

En une phrase 

Agent utilisateur d’outils 
	

Appelle des fonctions / APIs pour agir dans le monde réel. 

Processus 
	

Analyse → choisit l’outil → exécute → répond. 

Sorties structurées 
	

JSON = communication fiable entre systèmes. 

Fiabilité 
	

Gérer erreurs, retries, validation automatique. 

Frameworks utiles 
	

LangChain Tools, Semantic Kernel Skills, CrewAI. 

 