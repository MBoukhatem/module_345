# Module 3 : Les Agents Enrichis par la Connaissance (RAG)

## 🎯 Objectif Général
Apprendre à créer un agent RAG (Retrieval-Augmented Generation) capable de chercher des informations dans des documents, d’ancrer ses réponses sur des sources vérifiables, et de corriger ses hallucinations.

---

## 📅 Planning & Structure
| Partie | Intitulé | Durée |
| :--- | :--- | :--- |
| 3.1 | Qu’est-ce que le RAG | 30 min |
| 3.2 | Embeddings (texte → vecteurs) | 1 h |
| 3.3 | Chunking et indexation | 1 h |
| 3.4 | Workflow RAG complet | 1 h |
| 3.5 | Évaluation de la précision et fidélité | 1 h |
| 3.6 | RAG avancé (requêtes, reranking, hybride) | 1 h |
| 3.7 | Évaluation et correction des hallucinations | 1 h |

**Total estimé : 6 heures | Date limite : Dimanche 23h59**

---

## 🧪 Laboratoires Pratiques

### Labo 1 — Introduction au RAG
* **Objectif :** Simulation manuelle (Comparaison LLM pur vs LLM + Connaissance).
* **Livrable :** Paragraphe d'analyse sur l'apport de la connaissance.

### Labo 2 — Embeddings 101
* **Objectif :** Transformer des phrases en vecteurs et mesurer la similarité cosinus.
* **Techno :** `sentence-transformers`.
* **Livrable :** Code + Tableau de similarité.

### Labo 3 — Chunking & Indexation
* **Objectif :** Découpage de PDF et stockage vectoriel.
* **Techno :** `PyPDF2`, `langchain`, `ChromaDB`.
* **Livrable :** Stats sur les chunks + preuve d'indexation.

### Labo 4 — Premier Agent RAG
* **Objectif :** Créer la chaîne de question-réponse (`RetrievalQA`).
* **Techno :** `gpt-4o-mini`, `langchain`.
* **Livrable :** Réponse sourcée.

### Labo 5 — Évaluation
* **Objectif :** Tester la pertinence, fidélité et précision sur 5 questions.
* **Livrable :** Tableau d'évaluation /5.

### Labo 6 — RAG Avancé
* **Objectif :** Optimiser via Query Rewriting et Reranking.
* **Livrable :** Analyse comparative de pertinence.

### Labo 7 — Anti-Hallucinations
* **Objectif :** Forcer l'ancrage et mettre en place une vérification croisée.
* **Livrable :** Tableau erreurs détectées/corrigées.

---

## 📦 Format du Rendu
1. **Code Source :** GitHub ou dossier compressé (Labs exécutables).
2. **Rapport PDF :** 6–8 pages (Résumés, captures, analyses).
3. **Base de données :** Preuve de l'indexation Chroma.