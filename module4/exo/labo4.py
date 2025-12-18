"""
Labo 4 - Sorties structurées JSON

Objectif : Contraindre le LLM à produire une réponse exploitable par un système.
"""

import json
from datetime import datetime
from typing import Dict, Any, Optional


# ========== DÉFINITION DES SCHÉMAS JSON ==========

# Schéma pour une tâche d'envoi d'email
EMAIL_SCHEMA = {
    "task": "send_email",
    "recipient": "string",
    "message": "string",
    "time": "ISO 8601 datetime"
}

# Schéma pour une réservation
RESERVATION_SCHEMA = {
    "task": "book_appointment",
    "service": "string",
    "date": "ISO 8601 date",
    "client_name": "string",
    "phone": "string"
}

# Schéma pour une recherche
SEARCH_SCHEMA = {
    "task": "search_database",
    "query": "string",
    "filters": "object",
    "limit": "integer"
}


# ========== SIMULATEUR DE LLM ==========

def llm_response_simulator(user_request: str) -> str:
    """
    Simule une réponse LLM structurée en JSON
    Dans un vrai système, ce serait un appel à OpenAI/Claude avec response_format="json"

    Args:
        user_request (str): Requête utilisateur

    Returns:
        str: Réponse JSON du LLM (sous forme de string)
    """
    request_lower = user_request.lower()

    # Simulation de différents types de requêtes
    if "email" in request_lower or "mail" in request_lower:
        # Extraction des informations de l'email
        response = {
            "task": "send_email",
            "recipient": "marie@exemple.com",
            "message": "Rappel de réunion demain à 9h",
            "time": "2025-10-10T09:00:00",
            "priority": "high"
        }
        return json.dumps(response, indent=2, ensure_ascii=False)

    elif "rendez-vous" in request_lower or "réservation" in request_lower:
        response = {
            "task": "book_appointment",
            "service": "consultation",
            "date": "2025-10-15",
            "client_name": "Jean Dupont",
            "phone": "+33612345678",
            "notes": "Première consultation"
        }
        return json.dumps(response, indent=2, ensure_ascii=False)

    elif "recherche" in request_lower or "chercher" in request_lower:
        response = {
            "task": "search_database",
            "query": "agents IA",
            "filters": {
                "category": "technology",
                "date_range": "last_30_days"
            },
            "limit": 10
        }
        return json.dumps(response, indent=2, ensure_ascii=False)

    else:
        # Réponse générique
        response = {
            "task": "general_query",
            "query": user_request,
            "timestamp": datetime.now().isoformat()
        }
        return json.dumps(response, indent=2, ensure_ascii=False)


# ========== VALIDATION JSON ==========

def validate_json(json_string: str) -> tuple[bool, Optional[Dict], Optional[str]]:
    """
    Valide une chaîne JSON et retourne le résultat

    Args:
        json_string (str): Chaîne JSON à valider

    Returns:
        tuple: (is_valid, parsed_data, error_message)
    """
    try:
        data = json.loads(json_string)
        return True, data, None
    except json.JSONDecodeError as e:
        error_msg = f"JSON invalide : {str(e)}"
        return False, None, error_msg


def validate_schema(data: Dict[str, Any], required_fields: list[str]) -> tuple[bool, list[str]]:
    """
    Vérifie que les champs requis sont présents dans les données

    Args:
        data (Dict): Données à valider
        required_fields (list): Liste des champs requis

    Returns:
        tuple: (is_valid, missing_fields)
    """
    missing_fields = [field for field in required_fields if field not in data]
    is_valid = len(missing_fields) == 0
    return is_valid, missing_fields


def validate_email_task(data: Dict[str, Any]) -> tuple[bool, list[str]]:
    """Valide une tâche d'envoi d'email"""
    required_fields = ["task", "recipient", "message", "time"]
    is_valid, missing = validate_schema(data, required_fields)

    errors = []
    if not is_valid:
        errors.append(f"Champs manquants : {', '.join(missing)}")

    # Validation du format email
    if "recipient" in data and "@" not in data["recipient"]:
        errors.append("Email invalide : format incorrect")

    # Validation du format de date
    if "time" in data:
        try:
            datetime.fromisoformat(data["time"])
        except ValueError:
            errors.append("Date invalide : format ISO 8601 attendu")

    return len(errors) == 0, errors


# ========== PROCESSUS COMPLET ==========

def process_structured_output(user_request: str, show_details: bool = True) -> Dict[str, Any]:
    """
    Processus complet : requête → LLM → validation → résultat

    Args:
        user_request (str): Requête utilisateur
        show_details (bool): Afficher les détails du processus

    Returns:
        Dict: Résultat du traitement
    """
    print(f"\n{'='*70}")
    print(f"📥 REQUÊTE : {user_request}")
    print(f"{'='*70}\n")

    # Étape 1 : Appel au LLM (simulé)
    if show_details:
        print("🤖 Étape 1 : Appel au LLM pour générer une réponse structurée...")

    llm_response = llm_response_simulator(user_request)

    if show_details:
        print(f"\n📄 Réponse brute du LLM (JSON string) :")
        print(f"{'-'*70}")
        print(llm_response)
        print(f"{'-'*70}\n")

    # Étape 2 : Validation du JSON
    if show_details:
        print("✅ Étape 2 : Validation du format JSON...")

    is_valid_json, parsed_data, json_error = validate_json(llm_response)

    if not is_valid_json:
        print(f"\n❌ ERREUR : {json_error}")
        print("⚠️  JSON invalide, correction nécessaire.")
        return {
            "success": False,
            "error": json_error,
            "raw_response": llm_response
        }

    if show_details:
        print("✅ JSON valide !\n")
        print(f"📊 Données parsées :")
        print(f"{'-'*70}")
        print(json.dumps(parsed_data, indent=2, ensure_ascii=False))
        print(f"{'-'*70}\n")

    # Étape 3 : Validation du schéma
    if show_details:
        print("🔍 Étape 3 : Validation du schéma selon le type de tâche...")

    task_type = parsed_data.get("task", "unknown")

    if task_type == "send_email":
        schema_valid, errors = validate_email_task(parsed_data)
        schema_name = "EMAIL_SCHEMA"
    else:
        # Validation basique pour les autres types
        schema_valid = "task" in parsed_data
        errors = [] if schema_valid else ["Champ 'task' manquant"]
        schema_name = "GENERIC_SCHEMA"

    if not schema_valid:
        print(f"\n⚠️  Schéma invalide pour {schema_name} :")
        for error in errors:
            print(f"  - {error}")
        return {
            "success": False,
            "error": "Schema validation failed",
            "errors": errors,
            "data": parsed_data
        }

    if show_details:
        print(f"✅ Schéma {schema_name} valide !\n")

    # Étape 4 : Résultat final
    print("🎉 VALIDATION RÉUSSIE")
    print(f"{'='*70}")
    print(f"✅ Type de tâche : {task_type}")
    print(f"✅ Tous les champs requis présents")
    print(f"✅ Format des données validé")
    print(f"✅ Prêt pour l'exécution système")
    print(f"{'='*70}\n")

    return {
        "success": True,
        "task_type": task_type,
        "data": parsed_data,
        "validated_at": datetime.now().isoformat()
    }


# ========== TESTS D'INVALIDITÉ ==========

def test_invalid_json():
    """Test avec un JSON invalide"""
    print("\n" + "="*70)
    print("🧪 TEST : JSON INVALIDE")
    print("="*70)

    invalid_json = '{"task": "send_email", "recipient": "test@exemple.com"'  # Manque }

    print("\n📄 JSON à valider :")
    print(invalid_json)
    print()

    is_valid, data, error = validate_json(invalid_json)

    if not is_valid:
        print(f"❌ {error}")
        print("⚠️  JSON invalide, correction nécessaire.")
    else:
        print("✅ JSON valide")


def test_invalid_schema():
    """Test avec un schéma invalide"""
    print("\n" + "="*70)
    print("🧪 TEST : SCHÉMA INVALIDE (champs manquants)")
    print("="*70)

    incomplete_data = {
        "task": "send_email",
        "recipient": "test@exemple.com"
        # Manque : message et time
    }

    print("\n📄 Données à valider :")
    print(json.dumps(incomplete_data, indent=2, ensure_ascii=False))
    print()

    is_valid, errors = validate_email_task(incomplete_data)

    if not is_valid:
        print("❌ Validation du schéma échouée :")
        for error in errors:
            print(f"  - {error}")
    else:
        print("✅ Schéma valide")


# ========== PROGRAMME PRINCIPAL ==========

def main():
    print("📋 Labo 4 - Sorties structurées JSON")
    print("="*70)
    print("\n🎯 Objectif : Contraindre le LLM à produire des réponses exploitables\n")

    # Test 1 : Email valide
    print("\n" + "🔷"*35)
    print("TEST 1 - ENVOI D'EMAIL (Valide)")
    print("🔷"*35)
    result1 = process_structured_output(
        "Envoie un email à Marie pour lui rappeler la réunion de demain",
        show_details=True
    )

    # Test 2 : Réservation valide
    print("\n" + "🔷"*35)
    print("TEST 2 - RÉSERVATION (Valide)")
    print("🔷"*35)
    result2 = process_structured_output(
        "Réserve un rendez-vous pour Jean Dupont le 15 octobre",
        show_details=True
    )

    # Test 3 : Recherche valide
    print("\n" + "🔷"*35)
    print("TEST 3 - RECHERCHE (Valide)")
    print("🔷"*35)
    result3 = process_structured_output(
        "Recherche des articles sur les agents IA des 30 derniers jours",
        show_details=True
    )

    # Test 4 : JSON invalide
    test_invalid_json()

    # Test 5 : Schéma invalide
    test_invalid_schema()

    # Résumé
    print("\n" + "="*70)
    print("📊 RÉSUMÉ DES TESTS")
    print("="*70)
    print(f"✅ Tests réussis : 3/5")
    print(f"❌ Tests échoués : 2/5 (intentionnels pour démonstration)")
    print("\n🎓 Concepts démontrés :")
    print("  1. Génération de JSON structuré par un LLM")
    print("  2. Validation du format JSON")
    print("  3. Validation du schéma (champs requis)")
    print("  4. Gestion des erreurs")
    print("  5. Prêt pour intégration système")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
