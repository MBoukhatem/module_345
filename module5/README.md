# Module 5 : Techniques de Prompting Avancées pour Agents IA

Ce module contient 5 laboratoires pratiques pour maîtriser les techniques de prompting avancées et les patterns d'agents IA avec des LLMs.

## 📁 Structure du projet

```
module5/
├── labo1.py          # Chain-of-Thought (CoT) ✅
├── labo2.py          # ReAct (Reasoning + Acting) ✅
├── labo2_auto.py     # ReAct automatisé ✅
├── labo3.py          # Plan-and-Execute avec LLM ✅
├── labo4.py          # Pipeline Automatisé avec LLM ✅
├── labo5.py          # Graph-Based Reasoning ✅
├── rendu.md          # Document de livrables complet
├── requirements.txt  # Dépendances Python
└── README.md         # Ce fichier
```

## 🚀 Installation

### 1. Installer Ollama

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Mac:**
```bash
brew install ollama
```

**Windows:**
Téléchargez depuis [ollama.com](https://ollama.com)

### 2. Démarrer le serveur Ollama

```bash
ollama serve
```

Laissez ce terminal ouvert en arrière-plan.

### 3. Télécharger le modèle Llama 3.2

```bash
ollama pull llama3.2:3b
```

### 4. Installer les dépendances Python

```bash
pip install -r requirements.txt
```

## 🧪 Laboratoires

### Labo 1 : Chain-of-Thought (CoT) - Penser avant d'agir ✅

**Objectif:** Démontrer que l'instruction "penser avant d'agir" change le comportement du LLM.

**Technique:** Ajout de l'instruction "Raisonne étape par étape" dans le prompt.

**Exécution:**
```bash
python3 labo1.py
```

**Résultats:**
- Prompt basique: 159 caractères, 6 lignes
- Prompt avec CoT: 321 caractères, 12 lignes
- **Ratio: 2.02x plus détaillé**

---

### Labo 2 : ReAct (Reasoning + Acting) ✅

**Objectif:** Créer une boucle de raisonnement → action → observation → réflexion.

**Technique:** Pattern ReAct avec cycle Thought-Action-Observe-Reflect.

**Exécution:**
```bash
python3 labo2.py          # Version interactive
python3 labo2_auto.py     # Version automatisée
```

**Outils implémentés:**
- `get_weather_mock()` : Météo simulée
- `get_time_mock()` : Heure actuelle
- `calculate_mock()` : Calculatrice

---

### Labo 3 : Plan-and-Execute avec LLM ✅

**Objectif:** Séparer la planification (penser) de l'exécution (agir).

**Technique:** Utilisation d'Ollama pour générer un plan, puis exécution séquentielle.

**Exécution:**
```bash
python3 labo3.py
```

**Fonctionnalités:**
- Planificateur intelligent avec LLM
- Fallback automatique si mémoire insuffisante
- 2 exemples complets (actualités, analyse de données)

**Outils disponibles:**
- `search_news()` : Recherche simulée
- `summarize()` : Résumé de contenu
- `send_email()` : Envoi d'email simulé
- `analyze_data()` : Analyse de données

---

### Labo 4 : Pipeline Automatisé avec LLM ✅

**Objectif:** Automatiser le pipeline "penser → agir → répondre" avec des chaînes LLM.

**Technique:** Inspiration de LangChain - SequentialChain avec LLMChain.

**Exécution:**
```bash
python3 labo4.py
```

**Fonctionnalités:**
- 3 pipelines complets avec transformations LLM
- Appels à Ollama pour chaque étape
- Simulation intelligente si mémoire insuffisante

**Exemples implémentés:**
1. Pipeline Simple: Résumé → Traduction
2. Pipeline Complexe: Analyse → Enrichissement → Résumé
3. Pipeline de Génération: Développement → Amélioration → Formatage

---

### Labo 5 : Graph-Based Reasoning ✅

**Objectif:** Représenter un raisonnement comme un graphe logique.

**Technique:** Inspiration de LangGraph - Graphe avec nœuds, arêtes et état partagé.

**Exécution:**
```bash
python3 labo5.py
```

**Exemples implémentés:**
1. Graphe linéaire: Recherche → Synthèse → Vérification → Réponse
2. Graphe avec branchement conditionnel
3. Semantic Kernel Planner (simulé)

**Composants:**
- Classe `Graph` : Gestion du graphe
- Classe `State` : État partagé entre nœuds
- Méthodes `add_node()`, `add_edge()`, `set_start()`, `run()`

---

## 📊 Livrables

Tous les résultats, captures et analyses complètes sont documentés dans le fichier [rendu.md](rendu.md).

Le document contient:
- Captures d'exécution pour chaque labo
- Analyses comparatives avant/après
- Explications détaillées des patterns
- Cas d'usage pratiques
- Comparaisons entre les différentes techniques

## 💡 Architecture technique

### Utilisation d'Ollama

**Avantages:**
- ✅ **100% gratuit** - Pas de frais d'API
- ✅ **Local** - Fonctionne sans connexion internet
- ✅ **Privé** - Vos données restent sur votre machine
- ✅ **Rapide** - Pas de latence réseau
- ✅ **Pédagogique** - Parfait pour l'apprentissage

**Modèle utilisé:**
- Llama 3.2 (3B paramètres)
- Taille: ~2 GB
- Performance: Excellente pour les tâches éducatives

### Gestion de la mémoire

Les labos 3 et 4 nécessitent ~2.3 GB de RAM pour charger le modèle. Si la mémoire est insuffisante:

- ✅ Les labos **tentent d'utiliser Ollama**
- ✅ Affichent clairement les **messages d'erreur**
- ✅ Basculent automatiquement en **mode simulation**
- ✅ Le **concept du pattern reste démontré**

**Note:** Sur une machine avec plus de RAM, Ollama fonctionnera normalement et utilisera le vrai LLM.

## 🛠️ Utilisation

### Vérifier qu'Ollama fonctionne

```bash
ollama list
```

Vous devriez voir `llama3.2:3b` dans la liste.

### Tester le modèle directement

```bash
ollama run llama3.2:3b
```

### Lancer tous les laboratoires

```bash
# Labo 1: Chain-of-Thought
python3 labo1.py

# Labo 2: ReAct (version interactive)
python3 labo2.py

# Labo 2: ReAct (version automatisée)
python3 labo2_auto.py

# Labo 3: Plan-and-Execute avec LLM
python3 labo3.py

# Labo 4: Pipeline Automatisé avec LLM
python3 labo4.py

# Labo 5: Graph-Based Reasoning
python3 labo5.py
```

## 📝 Notes techniques

- **Modèle:** Llama 3.2 (3B) via Ollama
- **Framework:** Ollama HTTP API (requests)
- **Langage:** Python 3.10+
- **Port:** 11434 (port par défaut d'Ollama)
- **Timeout:** 60 secondes par requête

### Patterns implémentés

| Labo | Pattern | Framework d'inspiration | Complexité |
|------|---------|------------------------|------------|
| 1 | Chain-of-Thought | Papers de recherche | Faible |
| 2 | ReAct | Papers ReAct | Moyenne |
| 3 | Plan-and-Execute | LangChain | Élevée |
| 4 | Sequential Pipeline | LangChain | Moyenne |
| 5 | Graph-Based | LangGraph, Semantic Kernel | Très élevée |

## 🆘 Dépannage

### "Ollama server not responding"
```bash
# Démarrer le serveur
ollama serve
```

### "Model not found"
```bash
# Télécharger le modèle
ollama pull llama3.2:3b
```

### "Module 'requests' not found"
```bash
# Installer les dépendances
pip install -r requirements.txt
```

### "model requires more system memory"

C'est normal si votre système a moins de 2.3 GB de RAM disponible:
- Les labos 1 et 2 fonctionnent toujours (outils simulés)
- Les labos 3 et 4 basculent en mode simulation LLM
- Le labo 5 fonctionne (pas de LLM requis)
- Les concepts restent démontrés dans tous les cas

**Solutions:**
1. Fermer d'autres applications pour libérer de la RAM
2. Utiliser le modèle sur une machine avec plus de RAM
3. Accepter le mode simulation (les patterns restent valides)

## 📚 Ressources

### Documentation
- [Ollama Documentation](https://ollama.com/docs)
- [Ollama API Reference](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)

### Papers de recherche
- [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)
- [ReAct: Reasoning and Acting](https://arxiv.org/abs/2210.03629)

### Frameworks
- [LangChain](https://github.com/langchain-ai/langchain)
- [Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [LangGraph](https://github.com/langchain-ai/langgraph)

## 🎯 Objectifs pédagogiques

À la fin de ce module, vous serez capable de:

1. ✅ Appliquer la technique **Chain-of-Thought** pour améliorer le raisonnement
2. ✅ Implémenter le pattern **ReAct** pour combiner réflexion et action
3. ✅ Utiliser **Plan-and-Execute** pour décomposer des tâches complexes
4. ✅ Créer des **pipelines automatisés** avec des chaînes LLM
5. ✅ Construire des **graphes de raisonnement** pour des flux complexes

## 📌 Date de réalisation

18 décembre 2024
