"""
Laboratoire 4 : Pipeline Automatisé (Penser → Agir → Répondre)
Objectif : Automatiser le pipeline "penser → agir → répondre"
"""

import requests
import time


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
        response = requests.post(url, json=data, timeout=60)
        if response.status_code == 200:
            result = response.json()
            llm_response = result.get('response', '').strip()
            return llm_response
        else:
            error_msg = response.json().get('error', f'Status code {response.status_code}')
            print(f"      ⚠️  Ollama erreur: {error_msg}")
            print(f"      💡 Mode simulation activé")
            return simulate_llm_response(prompt)
    except Exception as e:
        print(f"      ⚠️  Exception Ollama: {str(e)}")
        print(f"      💡 Mode simulation activé")
        return simulate_llm_response(prompt)


def simulate_llm_response(prompt):
    """
    Simule une réponse LLM réaliste si Ollama n'est pas disponible
    """
    time.sleep(0.5)  # Simule le temps de traitement

    # Détecte le type de tâche
    if "résume" in prompt.lower() or "summarize" in prompt.lower():
        if "anglais" in prompt.lower() or "english" in prompt.lower():
            return "[SIMULATION LLM] This summary presents key information concisely."
        return "[SIMULATION LLM] Ce résumé présente les informations clés de manière concise."

    if "traduis" in prompt.lower() or "translate" in prompt.lower():
        return "[SIMULATION LLM] AI agents transform business automation through intelligent decision-making."

    if "analyse" in prompt.lower() or "analyze" in prompt.lower():
        return "[SIMULATION LLM] Points clés: 1) Révolution IA, 2) Automatisation intelligente, 3) Impact sur l'industrie."

    if "enrichis" in prompt.lower() or "enrich" in prompt.lower():
        return "[SIMULATION LLM] Analyse enrichie: Les agents IA comme ChatGPT et Claude peuvent traiter 100k+ tokens de contexte."

    if "développe" in prompt.lower() or "develop" in prompt.lower():
        return "[SIMULATION LLM] L'IA transforme profondément le marché du travail en automatisant les tâches répétitives tout en créant de nouveaux métiers."

    if "améliore" in prompt.lower() or "improve" in prompt.lower():
        return "[SIMULATION LLM] Selon McKinsey (2024), l'IA pourrait automatiser 30% des tâches actuelles d'ici 2030, générant 13 billions de dollars de valeur économique."

    if "formate" in prompt.lower() or "format" in prompt.lower():
        return "[SIMULATION LLM] **L'IA et l'Avenir du Travail**\n\nL'intelligence artificielle redéfinit les métiers de demain."

    # Par défaut
    return "[SIMULATION LLM] Réponse simulée basée sur l'analyse du prompt."


# =============================================================================
# CHAÎNES (Chains) - Équivalent de LangChain
# =============================================================================

class LLMChain:
    """
    Chaîne simple qui applique un prompt au LLM
    """
    def __init__(self, llm_function, prompt_template, name="LLMChain"):
        self.llm = llm_function
        self.prompt_template = prompt_template
        self.name = name

    def run(self, input_text):
        """
        Exécute la chaîne avec le texte en entrée
        """
        # Construire le prompt complet
        if "{input}" in self.prompt_template:
            full_prompt = self.prompt_template.replace("{input}", input_text)
        else:
            full_prompt = f"{self.prompt_template}\n\n{input_text}"

        # Appeler le LLM
        result = self.llm(full_prompt)
        return result


class SequentialChain:
    """
    Chaîne séquentielle qui exécute plusieurs chaînes dans l'ordre
    """
    def __init__(self, chains):
        self.chains = chains

    def run(self, input_text):
        """
        Exécute toutes les chaînes séquentiellement
        """
        current_input = input_text
        results = []

        print("\n" + "="*70)
        print("⚙️  EXÉCUTION DU PIPELINE SÉQUENTIEL")
        print("="*70 + "\n")

        for i, chain in enumerate(self.chains, 1):
            print(f"🔗 Chaîne {i}/{len(self.chains)}: {chain.name}")
            print("─" * 70)

            # Afficher l'entrée (tronquée si trop longue)
            display_input = current_input[:200] + "..." if len(current_input) > 200 else current_input
            print(f"📥 Entrée: {display_input}")
            print(f"🔄 Traitement en cours avec le LLM...")

            # Exécuter la chaîne
            output = chain.run(current_input)

            # Afficher la sortie (tronquée si trop longue)
            display_output = output[:200] + "..." if len(output) > 200 else output
            print(f"📤 Sortie: {display_output}\n")

            results.append({
                "chain_number": i,
                "chain_name": chain.name,
                "input": current_input,
                "output": output
            })

            # La sortie devient l'entrée de la prochaine chaîne
            current_input = output

        print("="*70)
        print("✅ Pipeline complété!")
        print("="*70)

        return current_input, results


# =============================================================================
# EXEMPLE 1: Pipeline Simple (Résumé → Traduction)
# =============================================================================

def example_1_simple_pipeline():
    """
    Pipeline simple: Résumer → Traduire
    """
    print("\n" + "🔬" * 35)
    print("EXEMPLE 1 : Pipeline Simple (Résumé → Traduction avec LLM)")
    print("🔬" * 35)

    # Texte d'entrée
    input_text = """Les agents IA transforment l'automatisation des entreprises.
Ces systèmes intelligents peuvent maintenant comprendre le contexte, prendre des décisions
et exécuter des tâches complexes de manière autonome. Ils représentent une révolution
dans la façon dont les organisations optimisent leurs processus métier."""

    print(f"\n📝 Texte d'entrée:\n   {input_text[:100]}...\n")

    # Créer les chaînes avec LLM
    chain1 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Résume ce texte en 1-2 phrases concises:\n\n{input}",
        name="Résumé"
    )

    chain2 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Traduis ce texte en anglais:\n\n{input}",
        name="Traduction"
    )

    # Créer le workflow séquentiel
    workflow = SequentialChain(chains=[chain1, chain2])

    # Exécuter le pipeline
    final_output, results = workflow.run(input_text)

    # Afficher le résultat final
    print("\n" + "="*70)
    print("📊 RÉSULTAT FINAL")
    print("="*70)
    print(f"\n✨ Sortie finale: {final_output}\n")
    print("="*70)

    return results


# =============================================================================
# EXEMPLE 2: Pipeline Complexe (Analyse → Amélioration → Résumé)
# =============================================================================

def example_2_complex_pipeline():
    """
    Pipeline complexe: Analyser → Améliorer → Résumer
    """
    print("\n\n" + "🔬" * 35)
    print("EXEMPLE 2 : Pipeline Complexe (Analyse → Amélioration → Résumé avec LLM)")
    print("🔬" * 35)

    # Texte d'entrée
    input_text = """
    Les agents IA sont en train de révolutionner l'automatisation.
    Ils peuvent maintenant comprendre le contexte, prendre des décisions
    et exécuter des tâches complexes de manière autonome.
    """

    print(f"\n📝 Texte d'entrée:\n   {input_text.strip()}\n")

    # Créer les chaînes avec LLM
    chain1 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Analyse ce texte et identifie les 3 points clés:\n\n{input}",
        name="Analyse"
    )

    chain2 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Enrichis cette analyse avec un exemple concret:\n\n{input}",
        name="Enrichissement"
    )

    chain3 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Résume cette analyse enrichie en 2-3 phrases:\n\n{input}",
        name="Résumé"
    )

    # Créer le workflow séquentiel
    workflow = SequentialChain(chains=[chain1, chain2, chain3])

    # Exécuter le pipeline
    final_output, results = workflow.run(input_text.strip())

    # Afficher le résultat final
    print("\n" + "="*70)
    print("📊 RÉSULTAT FINAL")
    print("="*70)
    print(f"\n✨ Sortie finale:\n{final_output}\n")
    print("="*70)

    return results


# =============================================================================
# EXEMPLE 3: Pipeline de Génération de Contenu
# =============================================================================

def example_3_content_pipeline():
    """
    Pipeline: Idée → Développement → Formatage
    """
    print("\n\n" + "🔬" * 35)
    print("EXEMPLE 3 : Pipeline de Génération de Contenu avec LLM")
    print("🔬" * 35)

    # Idée d'entrée
    input_text = "L'impact de l'IA sur le travail"

    print(f"\n📝 Idée d'entrée:\n   {input_text}\n")

    # Créer les chaînes avec LLM
    chain1 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Développe cette idée en un paragraphe de 3-4 phrases:\n\n{input}",
        name="Développement"
    )

    chain2 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Améliore ce paragraphe en ajoutant des données ou statistiques pertinentes:\n\n{input}",
        name="Amélioration"
    )

    chain3 = LLMChain(
        llm_function=call_ollama,
        prompt_template="Formate ce texte en article professionnel avec un titre accrocheur:\n\n{input}",
        name="Formatage"
    )

    # Créer le workflow séquentiel
    workflow = SequentialChain(chains=[chain1, chain2, chain3])

    # Exécuter le pipeline
    final_output, results = workflow.run(input_text)

    # Afficher le résultat final
    print("\n" + "="*70)
    print("📊 RÉSULTAT FINAL")
    print("="*70)
    print(f"\n✨ Article généré:\n{final_output}\n")
    print("="*70)

    return results


# =============================================================================
# FONCTION PRINCIPALE
# =============================================================================

def main():
    """
    Fonction principale pour exécuter le Labo 4
    """
    print("\n" + "="*70)
    print("🧪 LABORATOIRE 4 : Pipeline Automatisé avec LLM")
    print("   Automatiser le pipeline 'Penser → Agir → Répondre'")
    print("="*70 + "\n")

    # Vérifier Ollama
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama détecté et fonctionnel")
        else:
            print("⚠️  Ollama ne répond pas correctement")
            return
    except:
        print("❌ Ollama n'est pas disponible. Lancez 'ollama serve' d'abord.")
        return

    # Exemple 1: Pipeline simple
    results_1 = example_1_simple_pipeline()

    # Pause entre les exemples
    print("\n\n⏳ Pause de 3 secondes...\n")
    time.sleep(3)

    # Exemple 2: Pipeline complexe
    results_2 = example_2_complex_pipeline()

    # Pause entre les exemples
    print("\n\n⏳ Pause de 3 secondes...\n")
    time.sleep(3)

    # Exemple 3: Pipeline de génération
    results_3 = example_3_content_pipeline()

    # Résumé final
    print("\n\n" + "="*70)
    print("📋 DESCRIPTION COMPLÈTE DES PIPELINES")
    print("="*70)

    print("\n🔹 EXEMPLE 1 : Pipeline Simple (Résumé → Traduction)")
    print("   Chaîne 1 [Résumé]     : Le LLM résume le texte en 1-2 phrases")
    print("   Chaîne 2 [Traduction] : Le LLM traduit le résumé en anglais")
    print("   → Résultat: Traduction anglaise concise du texte original")

    print("\n🔹 EXEMPLE 2 : Pipeline Complexe (Analyse → Amélioration → Résumé)")
    print("   Chaîne 1 [Analyse]        : Le LLM identifie les points clés")
    print("   Chaîne 2 [Enrichissement] : Le LLM ajoute des exemples concrets")
    print("   Chaîne 3 [Résumé]         : Le LLM résume l'analyse enrichie")
    print("   → Résultat: Analyse complète et synthétique")

    print("\n🔹 EXEMPLE 3 : Pipeline de Génération (Idée → Développement → Formatage)")
    print("   Chaîne 1 [Développement] : Le LLM développe l'idée en paragraphe")
    print("   Chaîne 2 [Amélioration]  : Le LLM ajoute des données pertinentes")
    print("   Chaîne 3 [Formatage]     : Le LLM formate en article professionnel")
    print("   → Résultat: Article complet et bien structuré")

    print("\n" + "="*70)
    print("🎯 CONCEPT CLÉ: Pipeline Automatisé avec LLM")
    print("="*70)
    print("""
Le pipeline automatisé avec LLM permet de:
  ✅ Enchaîner plusieurs transformations LLM automatiquement
  ✅ Chaque étape prend la sortie de la précédente
  ✅ Processus transparent et traçable
  ✅ Réutilisable et modulaire
  ✅ Puissance du LLM à chaque étape
  ✅ Génération de contenu complexe par composition

Avantages:
  • Qualité croissante à chaque étape
  • Spécialisation de chaque chaîne
  • Débogage facilité (sortie à chaque étape)
  • Flexibilité maximale
    """)

    print("="*70)
    print("✅ Labo 4 terminé!")
    print("="*70)


if __name__ == "__main__":
    main()
