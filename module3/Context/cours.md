# 📘 Module 3 : Fondamentaux du RAG (Retrieval-Augmented Generation)

## 3.1 Qu’est-ce que la Retrieval-Augmented Generation (RAG) ?

**Définition :** Le RAG est l'union de la **Recherche (Retrieval)** et de la **Génération**. Il permet de combiner un moteur de recherche sémantique avec la puissance rédactionnelle d'un LLM.

* **Sans RAG :** Le LLM puise uniquement dans sa mémoire interne (données d'entraînement figées), ce qui mène souvent à des hallucinations.
* **Avec RAG :** Le LLM agit comme un analyste consultant une bibliothèque de documents mise à jour en temps réel.



**Objectifs clés :**
1.  **Ancrage (Grounding) :** Baser les réponses sur des données vérifiables.
2.  **Réduction des hallucinations :** Minimiser les erreurs factuelles.
3.  **Personnalisation :** Donner accès à des données privées (PDF, FAQ internes).

---

## 3.2 Embeddings 101 (Texte → Vecteurs)

Les **embeddings** sont des listes de nombres (vecteurs) représentant le sens sémantique d'un texte.

* **Principe :** Plus deux phrases ont un sens proche, plus leurs vecteurs sont "proches" dans l'espace mathématique.
* **Exemple :** "Assurance habitation" et "Contrat maison" auront une forte similarité cosinus.

**Outils courants :**
* `text-embedding-3-small` (OpenAI)
* `all-MiniLM-L6-v2` (HuggingFace/Sentence-Transformers)

---

## 3.3 Découpage (Chunking) et Indexation

Puisque les LLM ont une fenêtre de contexte limitée, nous devons découper les documents.

### Étapes du processus :
1.  **Chargement :** Lecture des fichiers (PDF, TXT).
2.  **Chunking :** Découpage en segments (ex: 500 tokens avec un chevauchement pour garder le contexte).
3.  **Embedding :** Vectorisation de chaque segment.
4.  **Stockage :** Enregistrement dans une **Vector Database**.

| Étape | Outils Populaires |
| :--- | :--- |
| **Lecture** | PyPDF2, Unstructured |
| **Chunking** | LangChain TextSplitter |
| **Stockage** | ChromaDB, Pinecone, FAISS |

---

## 3.4 Workflow : Requête → Recherche → Génération

1.  **Requête :** L'utilisateur pose une question.
2.  **Embedding :** La question est transformée en vecteur.
3.  **Recherche :** Le système cherche les $k$ segments les plus proches dans la base vectorielle.
4.  **Contexte :** Les segments trouvés sont insérés dans le prompt du LLM.
5.  **Génération :** Le LLM répond en utilisant uniquement ce contexte.

> **Pseudo-code :**
> `context = retriever.get_relevant_documents(query)`
> `prompt = f"Réponds via ces sources : {context}. Question : {query}"`
> `answer = llm(prompt)`

---

## 3.5 Évaluer un système RAG

| Critère | Description | Outil |
| :--- | :--- | :--- |
| **Précision** | Les passages récupérés sont-ils utiles ? | RAGAS |
| **Fidélité** | La réponse est-elle fidèle aux sources ? | TruLens |
| **Rappel** | A-t-on trouvé toutes les infos nécessaires ? | LangSmith |

---

## 3.6 RAG Avancé

Pour passer d'un prototype à un système de production, on utilise :
* **Query Rewriting :** Le LLM reformule la question utilisateur pour mieux matcher avec les documents.
* **Reranking :** Un second modèle (Cross-Encoder) ré-ordonne les $k$ résultats pour ne garder que les plus pertinents.
* **Recherche Hybride :** Combine la recherche vectorielle (sens) et lexicale (mots-clés type BM25).

---

## 3.7 Évaluer et corriger les hallucinations

**Types d'erreurs :**
* **Factuelle :** Invente une date ou un nom.
* **Contextuelle :** Utilise le mauvais document pour répondre.

**Stratégies de correction :**
1.  **Strict Prompting :** "Réponds uniquement si l'info est présente."
2.  **Citations :** "Indique le numéro de page ou l'extrait source."
3.  **Vérification croisée :** Un deuxième agent critique la réponse du premier par rapport aux sources.
4.  **SelfCheckGPT :** Boucle de vérification de cohérence interne.

---
**Note :** *Ce document sert de base théorique pour la réalisation des Labos 1 à 7.*