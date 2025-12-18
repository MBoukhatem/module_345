4.1 Le concept d’“utilisation d’outils” (appel de fonctions LLM) 

4.2 Intégrer des APIs (météo, calendrier, email, etc.) 

4.3 Prise de décision dynamique — laisser le modèle choisir l’outil 

4.4 Sorties structurées (schémas JSON) 

4.5 Gestion des erreurs et stratégies de repli 

 

 

4.1 Le concept d’“utilisation d’outils” (LLM Function Calling) 

 Définition 

Un outil est une fonction externe (API, script, base de données, calcul, etc.) que le modèle peut invoquer automatiquement pour obtenir des informations ou effectuer une action. 

 Le LLM décide quand et comment appeler un outil selon la tâche demandée. 

Exemple : 

“Donne-moi la météo à Paris.” 

→ le modèle appelle l’API météo, récupère la réponse, puis formule la phrase finale. 

 

 

 Boucle générale 

Input utilisateur 
     ↓ 
LLM analyse la demande 
     ↓ 
Sélectionne un outil (API, calcul, DB…) 
     ↓ 
Appelle l’outil → obtient un résultat 
     ↓ 
Génère la réponse finale 
 
  

 

 4.2 Intégrer des APIs (météo, calendrier, email, etc.) 

Objectif 

Connecter ton agent à des services réels pour exécuter des actions utiles. 

 Étapes principales 

    Créer une fonction Python ou JS qui interroge une API. 

    Décrire cette fonction au LLM (nom, paramètres, sortie). 

    Laisser le modèle l’appeler dynamiquement. 

Exemple Python : 

def get_weather(city): 
    # appel API simulé 
    return f"Il fait 23°C à {city}" 
 
tools = [ 
  { 
    "type": "function", 
    "function": { 
      "name": "get_weather", 
      "description": "Obtenir la météo d'une ville", 
      "parameters": {"city": "string"} 
    } 
  } 
] 
 
  

L’agent choisit automatiquement d’appeler get_weather("Paris") si l’utilisateur le demande. 

💡 Idées d’intégration 

    API météo (OpenWeather, MeteoConcept) 

    API calendrier (Google Calendar) 

    API email (SendGrid, Gmail) 

    API finance, actualités, recherche, bases internes 

 

 

 4.3 Prise de décision dynamique — laisser le modèle choisir l’outil 

 Principe 

L’agent doit pouvoir analyser la demande et choisir le bon outil parmi plusieurs disponibles. 

Exemple : 

“Envoie un email à Marie demain à 9h.” 

→ outil “calendar” + outil “email”. 

 Méthodes 

    Fournir au LLM une liste d’outils avec description claire. 

    Utiliser le mécanisme function calling d’OpenAI ou ToolNode de LangGraph. 

    Implémenter une logique de router (agent décide quel outil utiliser). 

 Frameworks utiles 

    LangChain Tools 

    Semantic Kernel Skills 

    CrewAI Toolset 

 

 

 4.4 Sorties structurées (schémas JSON) 

 Objectif 

Forcer le modèle à produire des réponses au format structuré, afin de les traiter automatiquement. 

 Pourquoi ? 

    Facilite l’intégration dans des systèmes externes. 

    Évite les ambiguïtés textuelles. 

    Permet d’automatiser les workflows. 

 Exemple : 

{ 
  "task": "send_email", 
  "recipient": "marie@exemple.com", 
  "time": "2025-10-10T09:00:00", 
  "message": "Rappel de réunion" 
} 
 
  

 Bonnes pratiques 

    Définir un schéma JSON clair (Zod, Pydantic). 

    Utiliser le paramètre response_format="json" ou les outils JSONMode. 

    Toujours valider la sortie avant exécution. 

 

 

 4.5 Gestion des erreurs et stratégies de repli 

Objectif 

Rendre l’agent fiable : il doit savoir quoi faire quand un outil échoue. 

 Types d’erreurs 

Type 
	

Exemple 
	

Stratégie 

API Error 
	

404, timeout 
	

Réessayer ou informer l’utilisateur 

Bad Output 
	

Format invalide 
	

Vérification JSON + correction 

Decision Error 
	

Outil mal choisi 
	

Ajout d’un message réflexif (“Ce n’était pas l’outil correct…”) 

 Stratégies de repli (“fallback”) 

    Retry automatique (avec limite). 

    Passer à un autre outil si le premier échoue. 

    Demander confirmation à l’utilisateur. 

    Journaliser l’erreur pour diagnostic. 

 Outils recommandés 

    Tenacity (Python) → gestion de retries. 

    LangGraph Guards → vérifier la sortie avant exécution. 

    GuardrailsAI → contraintes de sécurité et format. 

 

 

 À retenir (Synthèse Ultra-Courte) 

Concept 
	

En une phrase 

Agent utilisateur d’outils 
	

Peut appeler des fonctions/API pour agir dans le monde réel. 

Mécanisme 
	

Analyse → choisit un outil → exécute → répond. 

Frameworks clés 
	

LangChain Tools, Semantic Kernel Skills, CrewAI. 

Sorties structurées 
	

Utiliser JSON / schemas pour fiabilité et intégration. 

Gestion d’erreurs 
	

Prévoir retries, fallback, validation. 

 

 

 