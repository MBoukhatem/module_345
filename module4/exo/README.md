# Module 4 - Les Agents Utilisateurs d'Outils

## 📋 Sommaire des Laboratoires

Ce dossier contient les 5 laboratoires pratiques du Module 4 sur les agents utilisateurs d'outils.

| Labo | Titre | Statut | Fichier |
|------|-------|--------|---------|
| 1 | Comprendre le Function Calling | ✅ Complété | [labo1.py](labo1.py) |
| 2 | Connecter une vraie API | ✅ Complété | [labo2.py](labo2.py) |
| 3 | Agent à décision dynamique | ✅ Complété | [labo3.py](labo3.py) |
| 4 | Sorties structurées JSON | ✅ Complété | [labo4.py](labo4.py) |
| 5 | Gestion d'erreurs et stratégies de repli | ✅ Complété | [labo5.py](labo5.py) |

---

## 🎯 Labo 1 - Comprendre le Function Calling

### Objectif
Comprendre le principe des outils et l'appel de fonctions par un LLM.

### Description
Ce laboratoire introduit le concept fondamental du "function calling" :
- Comment un LLM peut décider d'appeler une fonction
- Le processus d'analyse de la demande utilisateur
- L'exécution de la fonction avec les bons paramètres
- La génération d'une réponse finale

### Prérequis
- Python 3.x

### Installation
Aucune dépendance externe requise pour ce laboratoire.

### Utilisation

```bash
# Exécuter le script
python3 labo1.py
```

### Sortie attendue
```
Utilisateur : Quelle est la météo à Paris ?

Agent (analyse) : L'utilisateur demande la météo, je vais appeler la fonction get_weather()

Agent (appel fonction) : get_weather('Paris') -> 'Il fait 23°C à Paris'

Agent (réponse) : Il fait 23°C à Paris
```

### Structure du code

```python
def get_weather(city):
    """Fonction simulant un appel à une API météo"""
    return f"Il fait 23°C à {city}"
```

La fonction principale simule le processus complet :
1. **Prompt utilisateur** : "Quelle est la météo à Paris ?"
2. **Analyse par l'agent** : Identification de la fonction à appeler
3. **Appel de fonction** : `get_weather("Paris")`
4. **Réponse finale** : "Il fait 23°C à Paris"

### Concepts clés
- **Function Calling** : Capacité d'un LLM à invoquer des fonctions externes
- **Simulation d'agent** : Représentation du processus de décision d'un LLM
- **Outils** : Fonctions que l'agent peut utiliser pour accomplir des tâches

### Livrable
✅ Capture d'écran du script et de la sortie "Il fait 23°C à Paris"

---

## 🌐 Labo 2 - Connecter une vraie API

### Objectif
Intégrer une API réelle (OpenWeather) pour obtenir des données météorologiques en temps réel.

### Description
Ce laboratoire connecte votre agent à une API externe réelle :
- Appel HTTP vers l'API OpenWeather
- Gestion de la clé API via variables d'environnement
- Parsing de la réponse JSON
- Extraction et formatage des données

### Prérequis
- Python 3.x
- Compte OpenWeather (gratuit) : https://openweathermap.org/api
- Clé API OpenWeather

### Installation

```bash
# Installer les dépendances
pip install -r requirements.txt

# Configurer la clé API
cp .env.example .env
# Éditer .env et ajouter votre clé API
```

### Configuration

1. Créez un compte sur [OpenWeather](https://openweathermap.org/api)
2. Obtenez votre clé API gratuite
3. Créez un fichier `.env` :

```bash
OPENWEATHER_KEY=votre_cle_api_ici
```

4. Exportez la variable d'environnement :

```bash
export OPENWEATHER_KEY="votre_cle_api_ici"
```

### Utilisation

```bash
# Exécuter le script
python3 labo2.py
```

### Structure du code

```python
def get_weather(city):
    API_KEY = os.getenv("OPENWEATHER_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=fr"
    data = requests.get(url).json()
    return f"{data['weather'][0]['description']} et {data['main']['temp']}°C à {city}"
```

### Concepts clés
- **API REST** : Communication avec un service externe via HTTP
- **Variables d'environnement** : Sécurisation des clés API
- **Parsing JSON** : Extraction de données structurées
- **Gestion d'erreurs HTTP** : Traitement des erreurs réseau

### Structure JSON de la réponse API

La réponse de l'API OpenWeather contient plusieurs niveaux de données :

```json
{
  "weather": [
    {
      "description": "ciel dégagé",
      "main": "Clear"
    }
  ],
  "main": {
    "temp": 23.5,
    "feels_like": 22.8,
    "humidity": 65
  },
  "name": "Paris"
}
```

**Champs principaux :**
- `weather[0].description` : Description textuelle de la météo
- `main.temp` : Température actuelle en °C
- `main.feels_like` : Température ressentie
- `main.humidity` : Taux d'humidité en %

### Livrable
✅ Résultat API réel + code + paragraphe expliquant la structure JSON

---

## 🤖 Labo 3 - Agent à décision dynamique

### Objectif
Donner au LLM la capacité de choisir l'outil selon la requête utilisateur.

### Description
Ce laboratoire crée un agent intelligent capable de :
- Analyser une requête en langage naturel
- Choisir automatiquement l'outil approprié parmi plusieurs options
- Extraire les paramètres nécessaires
- Exécuter l'outil sélectionné
- Retourner le résultat à l'utilisateur

### Prérequis
- Python 3.x
- Bibliothèque `pytz` pour la gestion des fuseaux horaires

### Installation

```bash
# Installer pytz si nécessaire
pip install pytz
```

### Utilisation

```bash
# Exécuter le script
python3 labo3.py
```

### Outils disponibles

L'agent dispose de **3 outils** :

1. **`get_weather(city)`** : Obtenir la météo d'une ville
2. **`get_news(topic)`** : Lire les actualités sur un sujet
3. **`get_time(city)`** : Obtenir l'heure locale d'une ville

### Structure du code

#### Définition des outils

```python
tools = [
    {
        "name": "get_weather",
        "description": "Obtenir la météo d'une ville",
        "parameters": ["city"],
        "function": get_weather
    },
    {
        "name": "get_news",
        "description": "Lire les actualités sur un sujet",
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
```

#### Processus de décision

```python
def analyze_query(user_query):
    """Analyse la requête et choisit l'outil approprié"""
    # Détection de mots-clés
    # Extraction des paramètres
    # Retourne l'outil et les paramètres

def execute_tool(tool_name, parameters):
    """Exécute l'outil sélectionné"""
    # Trouve l'outil dans la liste
    # Exécute avec les paramètres
    # Retourne le résultat
```

### Concepts clés
- **Analyse de requête** : Identification de l'intention utilisateur
- **Sélection dynamique** : Choix automatique de l'outil approprié
- **Extraction de paramètres** : Récupération des informations nécessaires
- **Routage** : Redirection vers la bonne fonction
- **Tool Registry** : Liste centralisée des outils disponibles

### Exemple d'exécution

#### Requête 1 : Météo
```
📥 REQUÊTE : "Quelle est la météo à Paris ?"

📊 Décision :
  ├─ Outil : get_weather
  ├─ Paramètres : {'city': 'Paris'}
  └─ Confiance : haute

✅ RÉSULTAT : Météo à Paris : ciel dégagé, 23°C
```

#### Requête 2 : Actualités
```
📥 REQUÊTE : "Donne-moi les actualités sur la technologie"

📊 Décision :
  ├─ Outil : get_news
  ├─ Paramètres : {'topic': 'technologie'}
  └─ Confiance : haute

✅ RÉSULTAT : 📰 Actualité technologie : Nouvelle avancée en IA
```

#### Requête 3 : Heure
```
📥 REQUÊTE : "Quelle heure est-il à Tokyo ?"

📊 Décision :
  ├─ Outil : get_time
  ├─ Paramètres : {'city': 'Tokyo'}
  └─ Confiance : haute

✅ RÉSULTAT : 🕐 Heure à Tokyo : 18:53:15
```

### Avantages de cette approche

1. **Flexibilité** : Ajouter de nouveaux outils facilement
2. **Évolutivité** : Scaling vers des dizaines d'outils
3. **Maintenabilité** : Code modulaire et organisé
4. **Extensibilité** : Intégration facile avec des LLMs réels (OpenAI, Anthropic)

### Vers un vrai LLM

Dans un système de production, on remplacerait `analyze_query()` par :

```python
# Avec OpenAI
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": user_query}],
    tools=tools,
    tool_choice="auto"
)

# Avec Anthropic Claude
response = anthropic.messages.create(
    model="claude-3-5-sonnet-20241022",
    tools=tools,
    messages=[{"role": "user", "content": user_query}]
)
```

### Livrable
✅ Capture montrant l'agent choisissant automatiquement la bonne fonction

---

## 📄 Labo 4 - Sorties structurées JSON

### Objectif
Contraindre le LLM à produire une réponse exploitable par un système.

### Description
Ce laboratoire démontre comment :
- Définir des schémas JSON structurés
- Forcer un LLM à respecter un format de sortie
- Valider le format JSON
- Valider le schéma (champs requis, types de données)
- Gérer les erreurs de format et de schéma

### Prérequis
- Python 3.x
- Module `json` (intégré)
- Module `datetime` (intégré)

### Installation
Aucune dépendance externe requise.

### Utilisation

```bash
# Exécuter le script
python3 labo4.py
```

### Schémas définis

Le laboratoire définit 3 schémas de sortie structurée :

#### 1. Schéma Email
```json
{
  "task": "send_email",
  "recipient": "marie@exemple.com",
  "message": "Rappel de réunion",
  "time": "2025-10-10T09:00:00"
}
```

#### 2. Schéma Réservation
```json
{
  "task": "book_appointment",
  "service": "consultation",
  "date": "2025-10-15",
  "client_name": "Jean Dupont",
  "phone": "+33612345678"
}
```

#### 3. Schéma Recherche
```json
{
  "task": "search_database",
  "query": "agents IA",
  "filters": {
    "category": "technology",
    "date_range": "last_30_days"
  },
  "limit": 10
}
```

### Processus de validation

Le système effectue une validation en 3 étapes :

```python
# Étape 1 : Validation du format JSON
try:
    data = json.loads(response)
except json.JSONDecodeError:
    print("⚠️ JSON invalide, correction nécessaire.")

# Étape 2 : Validation du schéma (champs requis)
required_fields = ["task", "recipient", "message", "time"]
missing = [f for f in required_fields if f not in data]

# Étape 3 : Validation des types et formats
if "@" not in data["recipient"]:
    print("Email invalide")
```

### Concepts clés
- **Schéma JSON** : Définition de la structure attendue
- **Validation syntaxique** : Vérification du format JSON
- **Validation sémantique** : Vérification des champs et types
- **Response format** : Contrainte de format pour les LLMs
- **Error handling** : Gestion des erreurs de parsing et validation

### Exemples d'exécution

#### Test 1 - JSON Valide
```
📥 REQUÊTE : Envoie un email à Marie pour rappeler la réunion

🤖 Réponse LLM :
{
  "task": "send_email",
  "recipient": "marie@exemple.com",
  "message": "Rappel de réunion demain à 9h",
  "time": "2025-10-10T09:00:00"
}

✅ JSON valide !
✅ Schéma EMAIL_SCHEMA valide !

🎉 VALIDATION RÉUSSIE
✅ Type de tâche : send_email
✅ Tous les champs requis présents
✅ Prêt pour l'exécution système
```

#### Test 2 - JSON Invalide (syntaxe)
```
📄 JSON à valider :
{"task": "send_email", "recipient": "test@exemple.com"

❌ JSON invalide : Expecting ',' delimiter: line 1 column 55
⚠️  JSON invalide, correction nécessaire.
```

#### Test 3 - Schéma Invalide (champs manquants)
```
📄 Données :
{
  "task": "send_email",
  "recipient": "test@exemple.com"
}

❌ Validation du schéma échouée :
  - Champs manquants : message, time
```

### Intégration avec LLMs réels

Dans un système de production :

#### OpenAI
```python
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": prompt}],
    response_format={"type": "json_object"}
)
```

#### Anthropic Claude
```python
# Via le prompt system
system = "Réponds uniquement en JSON valide au format: {task, recipient, message, time}"
response = anthropic.messages.create(
    model="claude-3-5-sonnet-20241022",
    system=system,
    messages=[{"role": "user", "content": prompt}]
)
```

### Avantages des sorties structurées

1. **Interopérabilité** : Communication fiable entre systèmes
2. **Automatisation** : Traitement programmatique sans parsing complexe
3. **Validation** : Détection immédiate des erreurs
4. **Typage fort** : Garantie de types de données
5. **Documentation** : Schémas auto-documentés

### Livrable
✅ Capture du JSON valide et validation réussie

---

## 🚨 Labo 5 - Gestion d'erreurs et stratégies de repli

### Objectif
Rendre l'agent résilient et fiable face aux défaillances.

### Description
Ce laboratoire implémente 5 stratégies de résilience :
- **Retry** : Réessai automatique avec délai
- **Fallback** : Repli vers des données alternatives
- **Circuit Breaker** : Protection contre les services défaillants
- **Validation** : Vérification et nettoyage des entrées
- **Messages clairs** : Communication transparente à l'utilisateur

### Prérequis
- Python 3.x
- Bibliothèque `tenacity` pour les retries

### Installation

```bash
# Installer tenacity
pip install tenacity
```

### Utilisation

```bash
# Exécuter le script
python3 labo5.py
```

### Stratégies implémentées

#### 1. Retry (Réessai automatique)

```python
from tenacity import retry, stop_after_attempt, wait_fixed

@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def get_weather_with_retry(city):
    """
    Réessaie jusqu'à 3 fois avec 2 secondes d'attente
    """
    result = api_simulator.call_api("weather", {"city": city})
    return f"Météo à {city} : {result['data']}"
```

#### 2. Fallback (Repli)

```python
def fallback_weather(city):
    """Données de secours en cas d'échec API"""
    fallback_data = {
        "Paris": "nuageux, ~20°C",
        "Lyon": "ensoleillé, ~22°C"
    }
    return f"⚠️ Mode dégradé - Météo : {fallback_data.get(city)}"

def get_weather_with_fallback(city):
    try:
        return get_weather_with_retry(city), "success"
    except RetryError:
        return fallback_weather(city), "fallback"
```

#### 3. Circuit Breaker (Disjoncteur)

```python
class CircuitBreaker:
    """Empêche les appels répétés à un service défaillant"""

    def __init__(self, failure_threshold=3, timeout=10):
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
        self.failure_count = 0

    def call(self, func, *args):
        if self.state == "OPEN":
            raise Exception("Circuit OPEN : service bloqué")
        # Exécution avec comptage des échecs
```

#### 4. Validation des entrées

```python
def validate_and_sanitize_input(city):
    """Valide et nettoie les entrées utilisateur"""
    if not city or len(city) < 2:
        raise ValueError("Nom de ville invalide")

    # Liste noire de caractères dangereux
    if any(char in city for char in ['<', '>', '{', '}']):
        raise ValueError("Caractères non autorisés")

    return city.strip()
```

### Exemples d'exécution

#### Test 1 - Retry réussi après 2 tentatives
```
🔍 Appel de get_weather_with_retry('Paris')...
    🔄 Tentative d'appel API pour Paris...
    ❌ Erreur: 503 Service Unavailable

    🔄 Tentative d'appel API pour Paris...
    ✅ Succès!

✅ SUCCÈS : Météo à Paris : ciel dégagé, 23°C
```

#### Test 2 - Fallback après échecs répétés
```
🔍 Appel de get_weather_with_fallback('Lyon')...
    🔄 Tentative d'appel API pour Lyon...
    ❌ Échec

    🔄 Tentative d'appel API pour Lyon...
    ❌ Échec

    🔄 Tentative d'appel API pour Lyon...
    ❌ Échec après 3 tentatives

    🔀 Basculement vers le mode fallback...

⚠️  FALLBACK ACTIVÉ : Mode dégradé - Météo approximative à Lyon : ensoleillé, ~22°C
ℹ️  Le service est temporairement limité.
```

#### Test 3 - Circuit Breaker activé
```
📞 Appel #1: ❌ 401 Unauthorized
📞 Appel #2: ❌ Timeout
📞 Appel #3: ❌ 503 Service Unavailable
    ⛔ Circuit OPEN : trop d'échecs (3)

📞 Appel #4: ❌ ⛔ Circuit OPEN : service bloqué pendant 7s
📞 Appel #5: ❌ ⛔ Circuit OPEN : service bloqué pendant 6s
```

#### Test 4 - Validation des entrées
```
Test: 'Paris' → ✅ VALIDE : 'Paris'
Test: '' → ✅ REJETÉ : Nom de ville requis
Test: 'P' → ✅ REJETÉ : Minimum 2 caractères
Test: 'Paris<script>' → ✅ REJETÉ : Caractères non autorisés
Test: '   Lyon   ' → ✅ VALIDE : 'Lyon'
```

### Concepts clés

- **Résilience** : Capacité à fonctionner malgré les défaillances
- **Retry logic** : Tentatives automatiques avec backoff
- **Graceful degradation** : Dégradation élégante du service
- **Circuit breaker pattern** : Protection contre les cascades d'échecs
- **Input validation** : Sécurité et robustesse
- **User communication** : Messages clairs sur l'état du système

### Avantages

| Stratégie | Bénéfice |
|-----------|----------|
| **Retry** | Résout les échecs temporaires |
| **Fallback** | Maintient le service avec données dégradées |
| **Circuit Breaker** | Évite la surcharge des services défaillants |
| **Validation** | Prévient les erreurs et injections |
| **Messages** | Transparence et confiance utilisateur |

### Cas d'usage en production

1. **APIs externes instables** : Météo, actualités, traduction
2. **Services microservices** : Communication inter-services
3. **Bases de données** : Réplication et basculement
4. **Paiements en ligne** : Fallback vers processeurs alternatifs
5. **Authentification** : Retry avec limitation anti-brute-force

### Livrable
✅ Logs montrant retry + fallback + message utilisateur clair

---

## 📝 Rendu Final

Le document de rendu final se trouve dans [rendu.md](rendu.md) et contient :
- Les captures d'écran de chaque laboratoire
- Le code commenté
- Les explications détaillées
- Les résultats obtenus

---

## 📚 Ressources

- [context/cours.md](../context/cours.md) - Notes de cours complètes
- [context/lab.md](../context/lab.md) - Instructions détaillées des laboratoires

---

## 🎓 Critères d'évaluation

| Critère | Points |
|---------|--------|
| Compréhension du concept d'outils / function calling | 2 |
| Intégration d'une API réelle | 4 |
| Décision dynamique entre plusieurs outils | 4 |
| Sortie structurée (JSON valide) | 3 |
| Gestion d'erreurs et fallback | 3 |
| Qualité du code et clarté du rendu | 3 |
| **Bonus** : Interface Streamlit ou API REST | +1 |

**Total** : 20 points (+ bonus)

---

## 📅 Date limite de rendu

**Dimanche 23h59**

Format : `Module4_NomPrenom.pdf`
