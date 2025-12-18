5.1 Au-delà du réflexe : raisonnement multi-étapes 

5.2 Modèle ReAct : Raisonner → Agir → Observer → Réfléchir 

5.3 Modèle Planificateur-Exécutant (Planner-Executor) 

5.4 Décomposition de tâches et conception de chaînes de raisonnement 

5.5 Introduction à LangGraph / Semantic Kernel Planners 

 

 5.1 Au-delà du réflexe : le raisonnement multi-étapes 

Les agents vus jusqu’ici (réactifs, à mémoire, utilisant des outils) exécutent une seule instruction à la fois. 

Mais dans la réalité, beaucoup de tâches nécessitent plusieurs étapes de réflexion et d’action. 

 Exemple : 

“Prépare-moi un résumé des actualités économiques d’aujourd’hui et envoie-le par e-mail.” 

 Ce n’est pas une seule action, mais une suite logique : 

    Rechercher les actualités. 

    Les résumer. 

    Générer un e-mail. 

    Envoyer le message. 

 Ce processus est dit multi-étapes ou raisonnement séquentiel. 

 Objectif : 

Donner à ton agent la capacité de planifier une séquence d’actions et de choisir la meilleure stratégie pour accomplir un objectif. 

 

 

 5.2 Modèle ReAct : Raisonner → Agir → Observer → Réfléchir 

Définition : 

Le modèle ReAct (Reason + Act) permet à un agent de penser avant d’agir, puis d’observer le résultat avant la prochaine étape. 

 Boucle ReAct : 

[Entrée utilisateur] 
   ↓ 
Raisonner (penser à voix haute) 
   ↓ 
Agir (utiliser un outil ou une fonction) 
   ↓ 
Observer (analyser le résultat) 
   ↓ 
Réfléchir (mettre à jour la stratégie) 
   ↓ 
Répéter jusqu’à la solution 
 
  

 Exemple : 

Question : Quelle est la température à Paris et dois-je prendre un parapluie ? 
→ Raisonnement : Je dois d’abord consulter la météo. 
→ Action : Appel API météo. 
→ Observation : Il pleut. 
→ Réflexion : Il faut un parapluie. 
→ Réponse finale : Il pleut à Paris, prends un parapluie ☔️. 
 
  

 Avantage : 

    Reproduction d’une pensée humaine logique. 

    Réduction des erreurs grâce à la boucle “observer → réfléchir”. 

    Très efficace pour les agents de recherche, diagnostic ou support technique. 

 

 

5.3 Modèle Planificateur-Exécutant (Planner-Executor) 

 Concept : 

Ce modèle sépare le cerveau et les mains de l’agent : 

    Le planificateur (Planner) → élabore la stratégie (les étapes à suivre). 

    L’exécutant (Executor) → exécute chaque étape concrètement. 

 Schéma : 

Input utilisateur 
   ↓ 
[ Planner ] → crée un plan 
   ↓ 
[ Executor ] → exécute les étapes 
   ↓ 
Résultat final 
 
  

 Exemple : 

“Rédige un rapport sur la cybersécurité.” 

→ Planner : “1. Trouver des sources. 2. Résumer. 3. Générer un rapport.” 

→ Executor : exécute chaque tâche, outil par outil. 

 Avantage : 

    Lisible et explicable (chaque étape est claire). 

    Plus fiable pour les workflows complexes. 

    Facilite la supervision humaine (“human-in-the-loop”). 

 

 

 5.4 Décomposition de tâches et chaînes de raisonnement 

 Objectif : 

Apprendre à “enseigner” au LLM à penser étape par étape (chain-of-thought). 

“Décomposer pour mieux résoudre.” 

 Techniques clés : 

Technique 
	

Description 
	

Exemple 

Chain-of-Thought (CoT) 
	

Forcer le raisonnement explicite 
	

“Explique ton raisonnement avant de répondre.” 

Tree-of-Thought (ToT) 
	

Explorer plusieurs pistes en parallèle 
	

Utile pour la recherche et la planification 

Step-by-Step Prompts 
	

“Détaille chaque étape avant la réponse finale.” 
	

Idéal pour apprentissage logique 

Task Decomposition 
	

Diviser une tâche complexe en sous-tâches indépendantes 
	

“Rechercher → Résumer → Synthétiser” 

🔧 Frameworks : 

    LangChain : LLMChain, SequentialChain, AgentExecutor. 

    LangGraph : permet de représenter le raisonnement sous forme de graphe d’étapes. 

    Semantic Kernel : “planners” qui traduisent un objectif en pipeline de fonctions. 

 

 

 5.5 Introduction à LangGraph / Semantic Kernel Planners 

 LangGraph 

Framework orienté “workflow logique” : tu définis ton raisonnement comme un graphe d’états. 

Exemple de graphe : 

START → Recherche → Synthèse → Vérification → Réponse 
 
  

Chaque nœud = une étape (tool, raisonnement, action). 

 Idéal pour orchestrer des agents complexes ou multi-agents. 

 Semantic Kernel (Microsoft) 

    Utilise des “skills” (compétences) pour chaque fonction. 

    Le planner décide quelles skills appeler et dans quel ordre. 

    S’intègre bien à Azure OpenAI et aux API d’entreprise. 

 Avantages des planners : 

    Logique explicite (auditable et traçable). 

    Facile à superviser et déboguer. 

    Compatible avec une gouvernance d’entreprise (Azure, compliance). 

 

 

 À retenir (Synthèse Ultra-Courte) 

Concept 
	

En une phrase 

Raisonnement multi-étapes 
	

L’agent décompose une tâche en plusieurs sous-actions. 

Modèle ReAct 
	

Boucle : Raisonner → Agir → Observer → Réfléchir. 

Planner-Executor 
	

Un agent planifie, un autre exécute. 

Décomposition de tâches 
	

Permet d’enseigner le “raisonnement étape par étape” au LLM. 

LangGraph / Semantic Kernel 
	

Frameworks pour orchestrer des plans et workflows logiques. 

 

 