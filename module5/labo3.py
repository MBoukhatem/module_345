"""
Laboratoire 3 : Plan-and-Execute (Planification et Exécution)
Objectif : Séparer la planification (penser) de l'exécution (agir)
"""

import requests
import json
import time
from datetime import datetime


# =============================================================================
# FONCTION OLLAMA
# =============================================================================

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

    try:
        print(f"   ⏳ Appel à Ollama ({model})...")
        response = requests.post(url, json=data, timeout=60)

        if response.status_code == 200:
            result = response.json()
            llm_response = result.get('response', '').strip()
            print(f"   ✅ Réponse reçue d'Ollama")
            return llm_response
        else:
            error_msg = response.json().get('error', f'Status code {response.status_code}')
            print(f"   ⚠️  Ollama erreur: {error_msg}")
            return f"Erreur: {error_msg}"
    except Exception as e:
        print(f"   ⚠️  Exception Ollama: {str(e)}")
        return f"Erreur: {str(e)}"


# =============================================================================
# OUTILS DISPONIBLES
# =============================================================================

def tool_search_news(topic):
    """
    Outil simulé pour rechercher des actualités
    """
    print(f"   🔍 Recherche d'actualités sur : {topic}")
    time.sleep(0.3)

    # Simulation de résultats de recherche
    news = [
        f"Nouvelle avancée en IA : Les modèles de langage atteignent de nouveaux sommets",
        f"La technologie {topic} révolutionne l'industrie",
        f"Dernières tendances en {topic} pour 2024"
    ]

    result = "\n   ".join([f"• {n}" for n in news])
    print(f"   ✅ Résultats trouvés:\n   {result}")
    return news


def tool_summarize(content):
    """
    Outil simulé pour résumer du contenu
    """
    print(f"   📝 Résumé de {len(content)} articles en cours...")
    time.sleep(0.3)

    summary = f"Résumé: Les actualités récentes montrent des développements importants. {len(content)} articles analysés."
    print(f"   ✅ Résumé créé: {summary}")
    return summary


def tool_send_email(summary, recipient="user@example.com"):
    """
    Outil simulé pour envoyer un email
    """
    print(f"   📧 Envoi d'email à {recipient}...")
    time.sleep(0.3)

    email_content = f"""
   ┌─────────────────────────────────────────────────────────┐
   │ 📨 EMAIL ENVOYÉ                                         │
   ├─────────────────────────────────────────────────────────┤
   │ À      : {recipient:<45} │
   │ Sujet  : Résumé des actualités                          │
   │ Date   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S'):<45} │
   ├─────────────────────────────────────────────────────────┤
   │ {summary:<55} │
   └─────────────────────────────────────────────────────────┘
    """
    print(email_content)
    print(f"   ✅ Email envoyé avec succès!")
    return "Email envoyé"


def tool_analyze_data(data):
    """
    Outil simulé pour analyser des données
    """
    print(f"   📊 Analyse de données en cours...")
    time.sleep(0.3)

    analysis = f"Analyse: {len(data)} points de données traités. Tendances positives détectées."
    print(f"   ✅ Analyse complétée: {analysis}")
    return analysis


# =============================================================================
# PLANIFICATEUR ET EXÉCUTEUR AVEC LLM
# =============================================================================

def planner_with_llm(goal):
    """
    Planificateur intelligent utilisant le LLM pour générer le plan
    """
    print("\n" + "="*70)
    print("🧠 PLANIFICATEUR - Génération du plan avec LLM")
    print("="*70)
    print(f"\n🎯 Objectif: {goal}\n")
    print("💭 Analyse de l'objectif avec le LLM...\n")

    # Prompt simplifié pour le LLM
    prompt = f"""Tâche: {goal}

Outils:
- search_news: chercher infos
- summarize: résumer
- send_email: envoyer email
- analyze_data: analyser données

Génère un plan en 3 étapes. Format:
1. [nom] outil:search_news param:IA
2. [nom] outil:summarize param:none
3. [nom] outil:send_email param:user@example.com

Plan:"""

    # Appeler le LLM
    llm_response = call_ollama(prompt)

    print(f"🤖 Réponse du LLM:\n{llm_response}\n")

    # Parser la réponse du LLM
    plan = parse_llm_plan(llm_response)

    if not plan:
        print("⚠️  Le LLM n'a pas généré un plan valide, utilisation du plan par défaut...")
        # Fallback: plan par défaut
        goal_lower = goal.lower()
        if "actualités" in goal_lower or "news" in goal_lower or "résumé" in goal_lower:
            plan = [
                ("Chercher info", "search_news", "IA"),
                ("Résumer", "summarize", None),
                ("Envoyer email", "send_email", "user@example.com")
            ]
        else:
            plan = [
                ("Recherche", "search_news", "général"),
                ("Analyse", "analyze_data", None),
                ("Résumé", "summarize", None)
            ]

    print("📋 Plan final généré:")
    print("─" * 70)
    for i, (step_name, tool, param) in enumerate(plan, 1):
        param_str = f" (param: {param})" if param else ""
        print(f"   {i}. {step_name} → outil: {tool}{param_str}")
    print("─" * 70)

    return plan


def parse_llm_plan(llm_response):
    """
    Parse la réponse du LLM pour extraire le plan
    """
    plan = []
    lines = llm_response.split('\n')

    for line in lines:
        line = line.strip()
        # Chercher les lignes qui commencent par un numéro
        if line and (line[0].isdigit() or line.startswith('-')):
            try:
                # Extraire le nom de l'étape
                if '[' in line and ']' in line:
                    step_name = line[line.index('[')+1:line.index(']')]
                else:
                    step_name = "Étape"

                # Extraire l'outil
                tool_name = None
                if 'outil:' in line.lower():
                    outil_part = line.lower().split('outil:')[1]
                    tool_name = outil_part.split()[0].strip()

                # Extraire le paramètre
                param = None
                if 'param:' in line.lower():
                    param_part = line.lower().split('param:')[1]
                    param_value = param_part.split()[0].strip()
                    if param_value != 'none':
                        param = param_value

                # Valider le nom d'outil
                valid_tools = ['search_news', 'summarize', 'send_email', 'analyze_data']
                if tool_name in valid_tools:
                    plan.append((step_name, tool_name, param))
            except:
                continue

    return plan


def executor(plan):
    """
    Exécuteur qui exécute le plan étape par étape
    """
    print("\n" + "="*70)
    print("⚙️  EXÉCUTEUR - Exécution séquentielle du plan")
    print("="*70 + "\n")

    results = []

    for i, (step_name, tool_name, param) in enumerate(plan, 1):
        print(f"🧩 Étape {i}/{len(plan)}: {step_name}")
        print("─" * 70)

        # Exécuter l'outil approprié
        if tool_name == "search_news":
            result = tool_search_news(param or "général")
        elif tool_name == "summarize":
            # Utiliser les résultats précédents
            previous_result = results[-1] if results else ["Aucune donnée"]
            result = tool_summarize(previous_result)
        elif tool_name == "send_email":
            # Utiliser le résumé précédent
            previous_result = results[-1] if results else "Aucun résumé"
            result = tool_send_email(previous_result, param or "user@example.com")
        elif tool_name == "analyze_data":
            previous_result = results[-1] if results else []
            result = tool_analyze_data(previous_result)
        else:
            print(f"   ⚠️  Outil inconnu: {tool_name}")
            result = "Erreur: outil non trouvé"

        results.append(result)
        print()

    print("="*70)
    print("✅ Exécution complétée!")
    print("="*70)

    return results


# =============================================================================
# EXEMPLES D'UTILISATION
# =============================================================================

def example_1_news_summary():
    """
    Exemple 1: Créer un résumé d'actualités et l'envoyer
    """
    print("\n" + "🔬" * 35)
    print("EXEMPLE 1 : Préparer un résumé des actualités avec LLM")
    print("🔬" * 35 + "\n")

    goal = "Préparer un résumé des actualités et l'envoyer"

    # Planification avec LLM
    plan = planner_with_llm(goal)

    # Exécution
    results = executor(plan)

    # Résumé final
    print("\n" + "="*70)
    print("📊 RÉSUMÉ FINAL")
    print("="*70)
    print(f"\n🎯 Objectif: {goal}")
    print(f"📋 Étapes planifiées: {len(plan)}")
    print(f"✅ Étapes exécutées: {len(results)}")
    print(f"🏆 Statut: SUCCÈS\n")
    print("="*70)

    return results


def example_2_data_analysis():
    """
    Exemple 2: Analyser des données et générer un rapport
    """
    print("\n\n" + "🔬" * 35)
    print("EXEMPLE 2 : Analyser des données avec LLM")
    print("🔬" * 35 + "\n")

    goal = "Analyser les données de vente et créer un rapport"

    plan = planner_with_llm(goal)
    results = executor(plan)

    print("\n" + "="*70)
    print("📊 RÉSUMÉ FINAL")
    print("="*70)
    print(f"\n🎯 Objectif: {goal}")
    print(f"📋 Étapes planifiées: {len(plan)}")
    print(f"✅ Étapes exécutées: {len(results)}")
    print(f"🏆 Statut: SUCCÈS\n")
    print("="*70)

    return results


# =============================================================================
# MAIN
# =============================================================================

def main():
    """
    Fonction principale pour exécuter le Labo 3
    """
    print("\n" + "="*70)
    print("🧪 LABORATOIRE 3 : Plan-and-Execute avec LLM")
    print("   Séparer la planification (penser) de l'exécution (agir)")
    print("="*70 + "\n")

    # Vérifier Ollama
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama détecté et fonctionnel\n")
        else:
            print("⚠️  Ollama ne répond pas correctement\n")
            return
    except:
        print("❌ Ollama n'est pas disponible. Lancez 'ollama serve' d'abord.\n")
        return

    # Exemple 1: Résumé d'actualités
    results_1 = example_1_news_summary()

    # Pause entre les exemples
    print("\n\n⏳ Pause de 3 secondes...\n")
    time.sleep(3)

    # Exemple 2: Analyse de données
    results_2 = example_2_data_analysis()

    # Résumé global
    print("\n\n" + "="*70)
    print("📋 CONCEPT CLÉ: Plan-and-Execute avec LLM")
    print("="*70)
    print("""
Le pattern Plan-and-Execute avec LLM sépare la réflexion de l'action:

  ✅ Phase 1 (PLANIFICATION): Le LLM analyse l'objectif et génère un plan
  ✅ Phase 2 (EXÉCUTION): Exécuter chaque étape séquentiellement

Avantages avec LLM:
  • Plan adaptatif généré par l'IA
  • Compréhension du langage naturel
  • Flexibilité pour différents types d'objectifs
  • Exécution prévisible et traçable
  • Facile à déboguer
    """)

    print("="*70)
    print("✅ Labo 3 terminé!")
    print("="*70)


if __name__ == "__main__":
    main()
