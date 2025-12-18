"""
Labo 5 - Gestion d'erreurs et stratégies de repli

Objectif : Rendre l'agent résilient et fiable.
"""

import time
import random
from datetime import datetime
from tenacity import retry, stop_after_attempt, wait_fixed, RetryError


# ========== SIMULATION D'API INSTABLE ==========

class UnstableAPISimulator:
    """Simule une API qui peut échouer de manière aléatoire"""

    def __init__(self, failure_rate=0.7):
        self.failure_rate = failure_rate
        self.call_count = 0

    def call_api(self, endpoint, params=None):
        """Simule un appel API avec un taux d'échec configurable"""
        self.call_count += 1

        # Simulation aléatoire d'échec
        if random.random() < self.failure_rate:
            error_types = [
                "Timeout: L'API n'a pas répondu",
                "401 Unauthorized: Clé API invalide",
                "503 Service Unavailable: Service temporairement indisponible",
                "429 Too Many Requests: Limite de requêtes atteinte",
                "500 Internal Server Error: Erreur serveur"
            ]
            raise Exception(random.choice(error_types))

        # Succès
        return {"status": "success", "data": f"Données de {endpoint}"}


# ========== STRATÉGIE 1 : RETRY (RÉESSAI) ==========

api_simulator = UnstableAPISimulator(failure_rate=0.6)


@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def get_weather_with_retry(city):
    """
    Fonction avec stratégie de retry automatique
    - Réessaie jusqu'à 3 fois
    - Attend 2 secondes entre chaque tentative
    """
    print(f"    🔄 Tentative d'appel API pour {city}...")
    result = api_simulator.call_api("weather", {"city": city})
    return f"Météo à {city} : {result['data']}"


# ========== STRATÉGIE 2 : FALLBACK (REPLI) ==========

def fallback_weather(city):
    """
    Fonction de repli quand l'API échoue
    Retourne des données par défaut ou en cache
    """
    fallback_data = {
        "Paris": "nuageux, ~20°C",
        "Lyon": "ensoleillé, ~22°C",
        "Marseille": "clair, ~25°C"
    }

    weather = fallback_data.get(city, "données non disponibles")
    return f"⚠️ Mode dégradé - Météo approximative à {city} : {weather} (dernière mise à jour : cache local)"


def get_weather_with_fallback(city):
    """
    Fonction avec gestion d'erreur et fallback
    """
    try:
        result = get_weather_with_retry(city)
        return result, "success"
    except RetryError as e:
        print(f"    ❌ Échec après {e.last_attempt.attempt_number} tentatives")
        print(f"    🔀 Basculement vers le mode fallback...")
        fallback_result = fallback_weather(city)
        return fallback_result, "fallback"
    except Exception as e:
        print(f"    ❌ Erreur inattendue : {e}")
        fallback_result = fallback_weather(city)
        return fallback_result, "fallback"


# ========== STRATÉGIE 3 : CIRCUIT BREAKER ==========

class CircuitBreaker:
    """
    Pattern Circuit Breaker : empêche les appels répétés à un service défaillant
    """

    def __init__(self, failure_threshold=3, timeout=10):
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN

    def call(self, func, *args, **kwargs):
        """Exécute la fonction avec protection circuit breaker"""

        # Si le circuit est ouvert, vérifier si on peut le réessayer
        if self.state == "OPEN":
            if time.time() - self.last_failure_time > self.timeout:
                print("    🔓 Circuit HALF_OPEN : tentative de récupération...")
                self.state = "HALF_OPEN"
            else:
                remaining = int(self.timeout - (time.time() - self.last_failure_time))
                raise Exception(f"⛔ Circuit OPEN : service bloqué pendant encore {remaining}s")

        try:
            result = func(*args, **kwargs)

            # Succès : réinitialiser le compteur
            if self.state == "HALF_OPEN":
                print("    ✅ Récupération réussie : circuit CLOSED")
            self.failure_count = 0
            self.state = "CLOSED"
            return result

        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = time.time()

            if self.failure_count >= self.failure_threshold:
                self.state = "OPEN"
                print(f"    ⛔ Circuit OPEN : trop d'échecs ({self.failure_count})")

            raise e


# ========== STRATÉGIE 4 : VALIDATION ET SANITIZATION ==========

def validate_and_sanitize_input(city):
    """Valide et nettoie les entrées utilisateur"""

    if not city or not isinstance(city, str):
        raise ValueError("⚠️ Erreur : le nom de la ville est requis")

    # Nettoyage
    city = city.strip()

    if len(city) < 2:
        raise ValueError("⚠️ Erreur : le nom de la ville doit contenir au moins 2 caractères")

    if len(city) > 50:
        raise ValueError("⚠️ Erreur : le nom de la ville est trop long")

    # Liste noire de caractères dangereux
    dangerous_chars = ['<', '>', '{', '}', ';', '|']
    if any(char in city for char in dangerous_chars):
        raise ValueError("⚠️ Erreur : caractères non autorisés détectés")

    return city


# ========== TESTS ET DÉMONSTRATIONS ==========

def test_retry_mechanism():
    """Test de la stratégie de retry"""
    print("\n" + "="*70)
    print("🧪 TEST 1 : STRATÉGIE DE RETRY (Réessai automatique)")
    print("="*70)

    print("\n📋 Configuration : 3 tentatives max, 2 secondes d'attente entre chaque")
    print("🎲 Taux d'échec simulé : 60%\n")

    try:
        print("🔍 Appel de get_weather_with_retry('Paris')...")
        result = get_weather_with_retry("Paris")
        print(f"\n✅ SUCCÈS : {result}")
    except RetryError as e:
        print(f"\n❌ ÉCHEC DÉFINITIF après {e.last_attempt.attempt_number} tentatives")
        print(f"📝 Dernière erreur : {e.last_attempt.exception()}")


def test_fallback_mechanism():
    """Test de la stratégie de fallback"""
    print("\n" + "="*70)
    print("🧪 TEST 2 : STRATÉGIE DE FALLBACK (Repli)")
    print("="*70)

    print("\n📋 Configuration : Retry + Fallback automatique en cas d'échec")
    print("🎲 Taux d'échec simulé : 60%\n")

    cities = ["Paris", "Lyon"]

    for city in cities:
        print(f"\n🔍 Appel de get_weather_with_fallback('{city}')...")
        result, status = get_weather_with_fallback(city)

        if status == "success":
            print(f"\n✅ SUCCÈS API : {result}")
        else:
            print(f"\n⚠️  FALLBACK ACTIVÉ : {result}")


def test_circuit_breaker():
    """Test du pattern circuit breaker"""
    print("\n" + "="*70)
    print("🧪 TEST 3 : CIRCUIT BREAKER (Disjoncteur)")
    print("="*70)

    print("\n📋 Configuration : Seuil = 3 échecs, Timeout = 10 secondes")
    print("🎲 Taux d'échec simulé : 90% (très instable)\n")

    # API très instable pour déclencher le circuit breaker
    unstable_api = UnstableAPISimulator(failure_rate=0.9)
    circuit = CircuitBreaker(failure_threshold=3, timeout=10)

    def unstable_call():
        return unstable_api.call_api("weather", {"city": "Paris"})

    # Faire plusieurs appels pour déclencher le circuit breaker
    for i in range(8):
        print(f"\n📞 Appel #{i+1}:")
        try:
            result = circuit.call(unstable_call)
            print(f"    ✅ Succès : {result}")
        except Exception as e:
            print(f"    ❌ {e}")

        time.sleep(0.5)


def test_input_validation():
    """Test de la validation des entrées"""
    print("\n" + "="*70)
    print("🧪 TEST 4 : VALIDATION DES ENTRÉES")
    print("="*70)

    test_inputs = [
        ("Paris", True),
        ("", False),
        ("P", False),
        ("A" * 60, False),
        ("Paris<script>", False),
        ("   Lyon   ", True),
        (None, False)
    ]

    print("\n📋 Test de différentes entrées :\n")

    for test_input, should_pass in test_inputs:
        try:
            sanitized = validate_and_sanitize_input(test_input)
            status = "✅ VALIDE" if should_pass else "⚠️  INATTENDU"
            print(f"  {status} : '{test_input}' → '{sanitized}'")
        except ValueError as e:
            status = "✅ REJETÉ" if not should_pass else "❌ INATTENDU"
            print(f"  {status} : '{test_input}' → {e}")


def test_comprehensive_error_handling():
    """Test complet avec toutes les stratégies combinées"""
    print("\n" + "="*70)
    print("🧪 TEST 5 : SYSTÈME COMPLET (Retry + Fallback + Validation)")
    print("="*70)

    print("\n📋 Scénario : Agent météo résilient avec toutes les protections\n")

    test_cities = ["Paris", "", "Tokyo<>", "Marseille"]

    for city in test_cities:
        print(f"\n{'─'*70}")
        print(f"🌍 Requête utilisateur : Météo pour '{city}'")
        print(f"{'─'*70}")

        try:
            # Étape 1 : Validation
            print("  📝 Étape 1 : Validation de l'entrée...")
            validated_city = validate_and_sanitize_input(city)
            print(f"  ✅ Validation OK : '{validated_city}'")

            # Étape 2 : Appel API avec retry + fallback
            print("  🌐 Étape 2 : Appel API avec protection...")
            result, status = get_weather_with_fallback(validated_city)

            # Étape 3 : Réponse à l'utilisateur
            print(f"\n  💬 Message utilisateur :")
            if status == "success":
                print(f"     ✅ {result}")
            else:
                print(f"     ⚠️  {result}")
                print(f"     ℹ️  Le service est temporairement limité. Les données affichées sont approximatives.")

        except ValueError as e:
            print(f"\n  💬 Message utilisateur :")
            print(f"     ❌ {e}")
            print(f"     ℹ️  Veuillez vérifier le nom de la ville et réessayer.")


# ========== PROGRAMME PRINCIPAL ==========

def main():
    print("🚨 Labo 5 - Gestion d'erreurs et stratégies de repli")
    print("="*70)
    print("\n🎯 Objectif : Rendre l'agent résilient et fiable\n")

    # Test 1 : Retry
    test_retry_mechanism()

    # Test 2 : Fallback
    test_fallback_mechanism()

    # Test 3 : Circuit Breaker
    test_circuit_breaker()

    # Test 4 : Validation
    test_input_validation()

    # Test 5 : Système complet
    test_comprehensive_error_handling()

    # Résumé
    print("\n" + "="*70)
    print("📊 RÉSUMÉ DES STRATÉGIES DE RÉSILIENCE")
    print("="*70)
    print("\n✅ Stratégies implémentées :")
    print("  1. 🔄 RETRY : Réessai automatique avec délai configurable")
    print("  2. 🔀 FALLBACK : Repli vers des données alternatives")
    print("  3. ⛔ CIRCUIT BREAKER : Protection contre les appels répétés")
    print("  4. 📝 VALIDATION : Vérification et nettoyage des entrées")
    print("  5. 💬 MESSAGES CLAIRS : Communication transparente à l'utilisateur")
    print("\n🎓 Résultat : Agent fiable même en cas de défaillance !")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
