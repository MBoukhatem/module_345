"""
Laboratoire 5 : Graph-Based Reasoning (Raisonnement basé sur des graphes)
Objectif : Représenter un raisonnement comme un graphe logique
"""

import time
from collections import defaultdict


# =============================================================================
# SIMULATEUR DE GRAPHE (inspiré de LangGraph)
# =============================================================================

class State:
    """
    État partagé entre les nœuds du graphe
    """
    def __init__(self):
        self.data = {}
        self.history = []

    def update(self, key, value):
        """Met à jour l'état"""
        self.data[key] = value
        self.history.append(f"Updated {key}: {value}")

    def get(self, key, default=None):
        """Récupère une valeur de l'état"""
        return self.data.get(key, default)


class Graph:
    """
    Graphe de raisonnement simulé (inspiré de LangGraph)
    """
    def __init__(self, name="Graph"):
        self.name = name
        self.nodes = {}
        self.edges = defaultdict(list)
        self.start_node = None
        self.state = State()

    def add_node(self, name, function):
        """Ajoute un nœud au graphe"""
        self.nodes[name] = function
        print(f"   📍 Nœud ajouté: {name}")

    def add_edge(self, from_node, to_node):
        """Ajoute une arête entre deux nœuds"""
        self.edges[from_node].append(to_node)
        print(f"   ➡️  Arête ajoutée: {from_node} → {to_node}")

    def set_start(self, node_name):
        """Définit le nœud de départ"""
        self.start_node = node_name
        print(f"   🚀 Nœud de départ: {node_name}")

    def visualize(self):
        """Affiche le graphe de manière visuelle"""
        print("\n" + "="*70)
        print("📊 VISUALISATION DU GRAPHE")
        print("="*70 + "\n")

        print("Nœuds:", ", ".join(self.nodes.keys()))
        print("\nConnexions:")
        for from_node, to_nodes in self.edges.items():
            for to_node in to_nodes:
                print(f"   {from_node} ──→ {to_node}")

        # Affichage ASCII du graphe
        print("\n" + "─"*70)
        print("Schéma du flux:")
        print("─"*70)

        visited = set()
        current = self.start_node

        def print_node_chain(node, indent=0):
            if node in visited or node not in self.nodes:
                return

            visited.add(node)
            prefix = "    " * indent

            if indent == 0:
                print(f"\n{prefix}┌─────────────────┐")
                print(f"{prefix}│ 🚀 {node:<14} │")
                print(f"{prefix}└─────────────────┘")
            else:
                print(f"{prefix}        ↓")
                print(f"{prefix}┌─────────────────┐")
                print(f"{prefix}│ {node:<16} │")
                print(f"{prefix}└─────────────────┘")

            # Récursif pour les nœuds suivants
            for next_node in self.edges.get(node, []):
                print_node_chain(next_node, indent)

        print_node_chain(self.start_node)
        print("\n" + "─"*70 + "\n")

    def run(self):
        """Exécute le graphe"""
        print("\n" + "="*70)
        print(f"⚙️  EXÉCUTION DU GRAPHE: {self.name}")
        print("="*70 + "\n")

        if not self.start_node:
            print("❌ Erreur: Aucun nœud de départ défini")
            return

        visited = set()
        current = self.start_node
        step = 1

        while current and current not in visited:
            visited.add(current)

            print(f"🔹 Étape {step}: Exécution du nœud '{current}'")
            print("─" * 70)

            # Exécuter la fonction du nœud
            if current in self.nodes:
                result = self.nodes[current](self.state)
                print(f"✅ Résultat: {result}")
            else:
                print(f"⚠️  Nœud '{current}' non trouvé")
                break

            # Trouver le nœud suivant
            next_nodes = self.edges.get(current, [])
            if next_nodes:
                current = next_nodes[0]  # Prend le premier nœud suivant
                print(f"➡️  Prochain nœud: {current}\n")
            else:
                print(f"🏁 Fin du graphe\n")
                current = None

            step += 1
            time.sleep(0.3)

        print("="*70)
        print("✅ Exécution du graphe terminée!")
        print("="*70)

        return self.state


# =============================================================================
# EXEMPLE 1: Graphe de traitement d'information
# =============================================================================

def example_1_info_processing_graph():
    """
    Graphe: Recherche → Synthèse → Vérification → Réponse
    """
    print("\n" + "🔬" * 35)
    print("EXEMPLE 1 : Graphe de Traitement d'Information")
    print("🔬" * 35 + "\n")

    print("📋 Construction du graphe:")
    print("─" * 70)

    # Créer le graphe
    graph = Graph(name="Info Processing")

    # Définir les fonctions des nœuds
    def recherche(state):
        """Recherche d'informations"""
        info = "Données sur la cybersécurité: vulnérabilités, attaques, protections"
        state.update("recherche", info)
        return f"📚 Informations collectées: {info}"

    def synthese(state):
        """Synthèse des informations"""
        info = state.get("recherche", "")
        summary = f"Résumé: {len(info.split(','))} points clés identifiés"
        state.update("synthese", summary)
        return f"📝 {summary}"

    def verification(state):
        """Vérification de la cohérence"""
        summary = state.get("synthese", "")
        check = "Vérification: Toutes les informations sont cohérentes ✓"
        state.update("verification", check)
        return f"✔️  {check}"

    def reponse(state):
        """Génération de la réponse finale"""
        final = "Rapport sur la cybersécurité généré avec succès"
        state.update("reponse", final)
        return f"📄 {final}"

    # Ajouter les nœuds
    graph.add_node("Recherche", recherche)
    graph.add_node("Synthèse", synthese)
    graph.add_node("Vérification", verification)
    graph.add_node("Réponse", reponse)

    # Ajouter les arêtes
    graph.add_edge("Recherche", "Synthèse")
    graph.add_edge("Synthèse", "Vérification")
    graph.add_edge("Vérification", "Réponse")

    # Définir le départ
    graph.set_start("Recherche")

    # Visualiser le graphe
    graph.visualize()

    # Exécuter le graphe
    final_state = graph.run()

    return final_state


# =============================================================================
# EXEMPLE 2: Graphe avec branchement conditionnel (simulé)
# =============================================================================

def example_2_conditional_graph():
    """
    Graphe avec branchement: Analyse → Validation → [Succès|Échec] → Fin
    """
    print("\n\n" + "🔬" * 35)
    print("EXEMPLE 2 : Graphe avec Branchement Conditionnel")
    print("🔬" * 35 + "\n")

    print("📋 Construction du graphe:")
    print("─" * 70)

    graph = Graph(name="Conditional Flow")

    def analyse(state):
        """Analyse des données"""
        score = 85
        state.update("score", score)
        return f"📊 Score d'analyse: {score}/100"

    def validation(state):
        """Validation du score"""
        score = state.get("score", 0)
        is_valid = score >= 70
        state.update("is_valid", is_valid)
        return f"✓ Validation: {'Succès' if is_valid else 'Échec'} (score: {score})"

    def success(state):
        """Branche succès"""
        return "🎉 Traitement réussi - Génération du rapport final"

    # Note: Dans un vrai graphe, on pourrait avoir un nœud "failure"
    # Pour cet exemple, on suit toujours le chemin du succès

    graph.add_node("Analyse", analyse)
    graph.add_node("Validation", validation)
    graph.add_node("Succès", success)

    graph.add_edge("Analyse", "Validation")
    graph.add_edge("Validation", "Succès")

    graph.set_start("Analyse")

    graph.visualize()
    final_state = graph.run()

    return final_state


# =============================================================================
# SEMANTIC KERNEL PLANNER (Simulé)
# =============================================================================

class SKPlanner:
    """
    Simulateur de Semantic Kernel Planner
    """
    def __init__(self):
        self.skills = {
            "recherche": "Rechercher des informations",
            "analyse": "Analyser des données",
            "synthese": "Créer une synthèse",
            "redaction": "Rédiger un document",
            "verification": "Vérifier la qualité"
        }

    def create_plan(self, goal):
        """
        Crée un plan pour atteindre l'objectif
        """
        print(f"\n🎯 Objectif: {goal}\n")
        print("🧠 Génération du plan...")
        time.sleep(0.5)

        # Déterminer les étapes selon l'objectif
        if "rapport" in goal.lower():
            steps = [
                {"step": 1, "skill": "recherche", "description": "Collecter les informations nécessaires"},
                {"step": 2, "skill": "analyse", "description": "Analyser les données collectées"},
                {"step": 3, "skill": "synthese", "description": "Synthétiser les résultats"},
                {"step": 4, "skill": "redaction", "description": "Rédiger le rapport"},
                {"step": 5, "skill": "verification", "description": "Vérifier et valider le rapport"}
            ]
        else:
            steps = [
                {"step": 1, "skill": "analyse", "description": "Analyser l'objectif"},
                {"step": 2, "skill": "synthese", "description": "Créer une solution"}
            ]

        return Plan(goal, steps)


class Plan:
    """
    Plan généré par le Semantic Kernel Planner
    """
    def __init__(self, goal, steps):
        self.goal = goal
        self.steps = steps

    def display(self):
        """Affiche le plan"""
        print("\n" + "="*70)
        print("📋 PLAN GÉNÉRÉ")
        print("="*70)
        print(f"\n🎯 Objectif: {self.goal}\n")
        print("Étapes du plan:")
        print("─" * 70)

        for step in self.steps:
            print(f"  {step['step']}. [{step['skill'].upper()}] {step['description']}")

        print("─" * 70)

    def execute(self):
        """Exécute le plan (simulation)"""
        print("\n" + "="*70)
        print("⚙️  EXÉCUTION DU PLAN")
        print("="*70 + "\n")

        for step in self.steps:
            print(f"🔹 Étape {step['step']}/{len(self.steps)}: {step['skill'].upper()}")
            print(f"   📝 {step['description']}")
            time.sleep(0.3)
            print(f"   ✅ Complété\n")

        print("="*70)
        print("✅ Plan exécuté avec succès!")
        print("="*70)


def example_3_semantic_kernel():
    """
    Exemple de planification avec Semantic Kernel (simulé)
    """
    print("\n\n" + "🔬" * 35)
    print("EXEMPLE 3 : Semantic Kernel Planner (Simulé)")
    print("🔬" * 35 + "\n")

    goal = "Créer un rapport sur la cybersécurité."

    planner = SKPlanner()
    plan = planner.create_plan(goal)

    plan.display()
    plan.execute()

    return plan


# =============================================================================
# FONCTION PRINCIPALE
# =============================================================================

def main():
    """
    Fonction principale pour exécuter le Labo 5
    """
    print("\n" + "="*70)
    print("🧪 LABORATOIRE 5 : Graph-Based Reasoning")
    print("   Représenter un raisonnement comme un graphe logique")
    print("="*70 + "\n")

    # Exemple 1: Graphe linéaire
    state1 = example_1_info_processing_graph()

    # Exemple 2: Graphe avec branchement
    state2 = example_2_conditional_graph()

    # Exemple 3: Semantic Kernel Planner
    plan = example_3_semantic_kernel()

    # Résumé final
    print("\n\n" + "="*70)
    print("📊 RÉSUMÉ DES CONCEPTS")
    print("="*70)

    print("\n🔹 CONCEPT 1 : Graphe de Raisonnement")
    print("   • Représentation visuelle du flux de pensée")
    print("   • Nœuds = Étapes de traitement")
    print("   • Arêtes = Transitions entre étapes")
    print("   • État partagé entre les nœuds")

    print("\n🔹 CONCEPT 2 : Planification Intelligente")
    print("   • Génération automatique d'un plan d'action")
    print("   • Sélection des compétences appropriées")
    print("   • Orchestration des étapes")

    print("\n🔹 AVANTAGES DU GRAPHE:")
    print("   ✅ Visualisation claire du processus")
    print("   ✅ Facilite le débogage")
    print("   ✅ Permet des flux complexes (branches, boucles)")
    print("   ✅ Réutilisable et modulaire")

    print("\n" + "="*70)
    print("✅ Labo 5 terminé!")
    print("="*70)


if __name__ == "__main__":
    main()
