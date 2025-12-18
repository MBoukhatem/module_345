#!/usr/bin/env python3
"""
Labo 4 - Premier Agent RAG
Pipeline complet : Indexation ChromaDB + Retrieval + Génération avec Ollama
"""

import json
from pathlib import Path
from PyPDF2 import PdfReader

# Imports LangChain
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain.schema import Document

def simple_text_splitter(text, chunk_size=500, chunk_overlap=100):
    """
    Découpe le texte en chunks avec chevauchement
    Version simplifiée pour cohérence avec Labo 3
    """
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start = end - chunk_overlap

    return chunks

def main():
    """Fonction principale pour le Labo 4"""
    print("=" * 80)
    print("LABO 4 - PREMIER AGENT RAG COMPLET")
    print("Indexation ChromaDB + Retrieval + Génération avec Ollama")
    print("=" * 80)
    print()

    # Créer le dossier de résultats
    Path("resultats").mkdir(exist_ok=True)

    # ========================================================================
    # ÉTAPE 1 : Extraction et Chunking du PDF
    # ========================================================================
    print("📄 ÉTAPE 1 : Extraction et Chunking du PDF")
    print("-" * 80)
    pdf_path = "data/Lion.pdf"

    try:
        print(f"Lecture du PDF : {pdf_path}")
        reader = PdfReader(pdf_path)
        print(f"✅ PDF chargé ({len(reader.pages)} pages)")
        print()

        # Extraire le texte
        print("Extraction du texte...")
        text = ""
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            text += page_text
            print(f"   Page {i+1}/{len(reader.pages)} : {len(page_text)} caractères")

        print()
        print(f"✅ Extraction terminée : {len(text)} caractères")
        print()

    except Exception as e:
        print(f"❌ Erreur lors de l'extraction : {e}")
        return

    # Chunking
    print("✂️  Découpage en chunks...")
    chunk_size = 500
    chunk_overlap = 100
    chunks = simple_text_splitter(text, chunk_size, chunk_overlap)
    print(f"✅ {len(chunks)} chunks créés")
    print()

    # ========================================================================
    # ÉTAPE 2 : Création de la base vectorielle ChromaDB
    # ========================================================================
    print("💾 ÉTAPE 2 : Indexation dans ChromaDB")
    print("-" * 80)

    print("Initialisation du modèle d'embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'}
    )
    print("✅ Modèle d'embeddings chargé (all-MiniLM-L6-v2)")
    print()

    # Créer des documents LangChain avec métadonnées
    print("Préparation des documents avec métadonnées...")
    documents = []
    for i, chunk in enumerate(chunks):
        doc = Document(
            page_content=chunk,
            metadata={
                "chunk_index": i,
                "source": "Lion.pdf",
                "size": len(chunk)
            }
        )
        documents.append(doc)
    print(f"✅ {len(documents)} documents préparés")
    print()

    # Créer la base vectorielle ChromaDB
    print("Indexation dans ChromaDB...")
    persist_directory = "chroma_db"
    vectordb = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name="labo4_lion_rag",
        persist_directory=persist_directory
    )
    print(f"✅ Base vectorielle créée : {persist_directory}/")
    print(f"   Collection : 'labo4_lion_rag'")
    print(f"   Dimension : 384")
    print(f"   Chunks indexés : {len(chunks)}")
    print()

    # ========================================================================
    # ÉTAPE 3 : Configuration du RAG Agent
    # ========================================================================
    print("🤖 ÉTAPE 3 : Configuration de l'Agent RAG")
    print("-" * 80)

    # Initialiser Ollama LLM
    print("Connexion à Ollama (llama3.2:3b)...")
    llm = Ollama(
        model="llama3.2:3b",
        base_url="http://localhost:11434"
    )
    print("✅ LLM Ollama connecté")
    print()

    # Créer le retriever
    print("Configuration du retriever (k=3)...")
    retriever = vectordb.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )
    print("✅ Retriever configuré pour récupérer top-3 chunks")
    print()

    # Créer la chaîne RAG
    print("Création de la chaîne RetrievalQA...")
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )
    print("✅ Chaîne RAG créée")
    print()

    # ========================================================================
    # ÉTAPE 4 : Test de l'Agent RAG
    # ========================================================================
    print("=" * 80)
    print("🔍 ÉTAPE 4 : TEST DE L'AGENT RAG")
    print("=" * 80)
    print()

    # Question de test
    query = "Quelle est l'espérance de vie du lion ?"
    print(f"❓ Question : \"{query}\"")
    print()

    # Exécuter la requête
    print("⏳ Recherche vectorielle + génération en cours...")
    print()

    try:
        result = qa_chain.invoke({"query": query})

        print("=" * 80)
        print("✅ RÉPONSE DE L'AGENT RAG")
        print("=" * 80)
        print()
        print(result["result"])
        print()

        # Afficher les sources utilisées
        print("=" * 80)
        print("📚 SOURCES UTILISÉES")
        print("=" * 80)
        print()

        sources_info = []
        for i, doc in enumerate(result["source_documents"], 1):
            print(f"[Source {i}]")
            print(f"Chunk Index : {doc.metadata['chunk_index']}")
            print(f"Taille : {doc.metadata['size']} caractères")
            print(f"Contenu (aperçu) :")
            preview = doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content
            print(f"  {preview}")
            print()

            sources_info.append({
                "source_number": i,
                "chunk_index": doc.metadata['chunk_index'],
                "size": doc.metadata['size'],
                "content_preview": doc.page_content[:200],
                "content_full": doc.page_content
            })

        # Sauvegarder les résultats
        print("=" * 80)
        print("💾 SAUVEGARDE DES RÉSULTATS")
        print("=" * 80)
        print()

        resultats = {
            "labo": "Labo 4 - Premier Agent RAG",
            "question": query,
            "reponse": result["result"],
            "nombre_sources": len(result["source_documents"]),
            "sources": sources_info,
            "configuration": {
                "llm": "llama3.2:3b (Ollama)",
                "embedding_model": "all-MiniLM-L6-v2",
                "vectordb": "ChromaDB",
                "collection": "labo4_lion_rag",
                "retriever_k": 3,
                "chunk_size": chunk_size,
                "chunk_overlap": chunk_overlap,
                "total_chunks_indexed": len(chunks)
            }
        }

        output_file = "resultats/labo4_rag_agent.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(resultats, f, ensure_ascii=False, indent=2)

        print(f"✅ Résultats sauvegardés : {output_file}")
        print()

    except Exception as e:
        print(f"❌ Erreur lors de l'exécution du RAG : {e}")
        print()
        print("💡 Vérifiez que :")
        print("   - Ollama est en cours d'exécution (ollama serve)")
        print("   - Le modèle llama3.2:3b est téléchargé (ollama pull llama3.2:3b)")
        return

    # ========================================================================
    # ÉTAPE 5 : Test de similarité manuelle (optionnel)
    # ========================================================================
    print("=" * 80)
    print("🔬 ÉTAPE 5 : TEST DE RECHERCHE VECTORIELLE")
    print("=" * 80)
    print()

    print("Test de recherche par similarité...")
    similar_docs = vectordb.similarity_search(query, k=3)
    print(f"✅ {len(similar_docs)} documents similaires trouvés")
    print()

    print("Top-3 chunks les plus pertinents :")
    for i, doc in enumerate(similar_docs, 1):
        preview = doc.page_content[:150] + "..." if len(doc.page_content) > 150 else doc.page_content
        print(f"\n[{i}] Chunk {doc.metadata['chunk_index']} ({doc.metadata['size']} chars)")
        print(f"    {preview}")
    print()

    # Stats finales
    print("=" * 80)
    print("✅ LABO 4 TERMINÉ AVEC SUCCÈS !")
    print("=" * 80)
    print()
    print(f"📊 Résumé :")
    print(f"   - PDF traité : {pdf_path}")
    print(f"   - Chunks indexés : {len(chunks)}")
    print(f"   - Base vectorielle : ChromaDB ({persist_directory}/)")
    print(f"   - Agent RAG : Opérationnel ✅")
    print(f"   - Question testée : \"{query}\"")
    print(f"   - Sources citées : {len(result['source_documents'])}")
    print()
    print("📝 Prochaines étapes :")
    print("   - Ajouter les résultats au rendu.md")
    print("   - Labo 5 : Évaluation de la qualité des réponses")
    print()


if __name__ == "__main__":
    main()
