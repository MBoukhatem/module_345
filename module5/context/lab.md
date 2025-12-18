MODULE 5 — RAISONNEMENT ET PLANIFICATION (ReAct / Planner) 

 Date limite de rendu : Dimanche 23 h 59 

  Objectif général : 

 Apprendre à construire des agents capables de raisonner sur plusieurs étapes, planifier des actions, et adapter leur comportement selon les résultats observés. 

 

 

 Plan du module 

Partie 
	

Intitulé 
	

Durée estimée 

5.1 
	

Au-delà du réflexe : raisonnement multi-étapes 
	

30 min 

5.2 
	

Modèle ReAct 
	

1 h 

5.3 
	

Modèle Planner / Executor 
	

1 h 30 

5.4 
	

Chaînes de raisonnement 
	

1 h 

5.5 
	

Introduction LangGraph / Semantic Kernel 
	

1 h 30 

Total estimé 
	

5 à 6 h 
	

 

 

 

 LABS PRATIQUES 

 

 

Labo 1 — Raisonnement multi-étapes (Chain-of-Thought) 

 Objectif : Enseigner au LLM à “penser avant d’agir”. 

Étapes 

1️⃣ Prompt basique : 

Question : 2 + 3 × 2 = ? 
  

2️⃣ Prompt amélioré : 

Raisonne étape par étape avant de donner la réponse finale. 
  

3️⃣ Compare les deux réponses. 

 But : Montrer que la simple instruction change le comportement. 

 Livrable : capture + courte analyse (avant/après). 

 

 

Labo 2 — Implémenter un agent ReAct 

 Objectif : Créer une boucle de raisonnement → action → observation → réflexion. 

Exemple Python 

from openai import OpenAI 
client = OpenAI() 
 
def react_agent(question): 
    reasoning = f"Je vais réfléchir à la question : {question}" 
    print("🧠 Raisonnement:", reasoning) 
    action = "appeler outil météo" if "météo" in question.lower() else "répondre directement" 
    print("⚙️ Action:", action) 
    observation = "Il pleut à Paris ☔️" if action == "appeler outil météo" else "Aucune observation" 
    reflection = f"Conclusion : {observation}" 
    print("🔍 Réflexion:", reflection) 
    return reflection 
 
react_agent("Quelle est la météo à Paris ?") 
  

 Livrable : journal d’exécution complet (4 étapes visibles). 

 

 

Labo 3 — Planner / Executor 

 Objectif : Séparer la planification (penser) de l’exécution (agir). 

Étapes 

1️⃣ Planner : 

def planner(goal): 
    return ["Chercher info", "Résumer", "Envoyer email"] 
  

2️⃣ Executor : 

def executor(plan): 
    for step in plan: 
        print("🧩 Étape :", step) 
  

3️⃣ Combine : 

goal = "Préparer un résumé des actualités et l’envoyer" 
plan = planner(goal) 
executor(plan) 
  

 Étendre : chaque étape appelle un vrai outil (recherche / résumé / email). 

 Livrable : capture du plan + exécution séquentielle. 

 

 

Labo 4 — Chaînes de raisonnement (LangChain SequentialChain) 

 Objectif : Automatiser le pipeline “penser → agir → répondre”. 

Exemple : 

from langchain import LLMChain 
from langchain.chains import SequentialChain 
from langchain.chat_models import ChatOpenAI 
 
llm = ChatOpenAI(model_name="gpt-4o-mini") 
chain1 = LLMChain(llm=llm, prompt="Résume ce texte :") 
chain2 = LLMChain(llm=llm, prompt="Traduis le résumé en anglais :") 
workflow = SequentialChain(chains=[chain1, chain2]) 
 
workflow.run("Les agents IA transforment l’automatisation des entreprises.") 
  

 Livrable : code + sortie finale + description des étapes. 

 

 

Labo 5 — Découverte de LangGraph / Semantic Kernel Planners 

 Objectif : Représenter un raisonnement comme un graphe logique. 

Étapes 

⃣ LangGraph (simulé) 

from langgraph.graph import Graph, State 
 
graph = Graph() 
graph.add_nodes(["Recherche", "Synthèse", "Vérification", "Réponse"]) 
graph.set_edges({ 
    "Recherche": "Synthèse", 
    "Synthèse": "Vérification", 
    "Vérification": "Réponse" 
}) 
graph.run() 
  

⃣ Semantic Kernel (planner conceptuel) 

goal = "Créer un rapport sur la cybersécurité." 
planner = SKPlanner() 
plan = planner.create_plan(goal) 
print(plan.steps) 
  

 Livrable : schéma du graphe + exécution simulée. 

 

 

 Format du rendu 

Élément 
	

Description 

Code GitHub / dossier compressé 
	

Labo 1→5 organisés 

PDF (6–8 pages) 
	

Résumé des expériences + captures 

Schéma / graphe 
	

représentation du raisonnement 

Nom du rendu 
	

Module5_NomPrenom.pdf 

Date limite 
	

Dimanche 23 h 59 

 

 

 Grille d’évaluation (sur 20 pts) 

Critère 
	

Points 

Compréhension du raisonnement multi-étapes 
	

2 

Implémentation ReAct fonctionnelle 
	

4 

Implémentation Planner / Executor 
	

4 

Chaîne de raisonnement LangChain / workflow 
	

3 

Introduction LangGraph / Semantic Kernel 
	

3 

Clarté du code et rendu PDF 
	

3 

Bonus (+1) 
	

Visualisation du graphe (Mermaid / PNG / Streamlit) 

 

 

Synthèse – À retenir 

Concept 
	

En une phrase 

Raisonnement multi-étapes 
	

L’agent décompose les tâches pour mieux réussir. 

ReAct 
	

Boucle : Raisonner → Agir → Observer → Réfléchir. 

Planner-Executor 
	

Le cerveau planifie, les mains exécutent. 

Décomposition de tâches 
	

“Pense étape par étape” améliore la fiabilité. 

LangGraph / Semantic Kernel 
	

Orchestrent les plans sous forme de graphes logiques. 

 

 