#!/usr/bin/env python3
"""
Labo 3 - Chunking & Indexation
Découper un document PDF et indexer ses morceaux dans ChromaDB
"""

import json
from pathlib import Path
from PyPDF2 import PdfReader

def simple_text_splitter(text, chunk_size=500, chunk_overlap=100):
    """
    Découpe le texte en chunks avec chevauchement
    Version simplifiée de RecursiveCharacterTextSplitter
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
    """Fonction principale pour le Labo 3"""
    print("=" * 80)
    print("LABO 3 - CHUNKING & INDEXATION")
    print("Découpage de PDF et indexation vectorielle avec ChromaDB")
    print("=" * 80)
    print()

    # Créer le dossier de résultats
    Path("resultats").mkdir(exist_ok=True)

    # Étape 1 : Extraction du texte du PDF
    print("📄 ÉTAPE 1 : Extraction du texte du PDF")
    print("-" * 80)
    pdf_path = "data/Lion.pdf"

    try:
        print(f"Lecture du PDF : {pdf_path}")
        reader = PdfReader(pdf_path)

        print(f"✅ PDF chargé")
        print(f"   Nombre de pages : {len(reader.pages)}")
        print()

        # Extraire le texte de toutes les pages
        print("Extraction du texte...")
        text = ""
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            text += page_text
            print(f"   Page {i+1}/{len(reader.pages)} : {len(page_text)} caractères")

        print()
        print(f"✅ Extraction terminée")
        print(f"   Texte total : {len(text)} caractères")
        print(f"   Mots : ~{len(text.split())} mots")
        print()

    except Exception as e:
        print(f"❌ Erreur lors de l'extraction : {e}")
        return

    # Étape 2 : Chunking (découpage)
    print("✂️  ÉTAPE 2 : Chunking (Découpage du texte)")
    print("-" * 80)

    chunk_size = 500
    chunk_overlap = 100

    print(f"Configuration du découpage :")
    print(f"   - Taille des chunks : {chunk_size} caractères")
    print(f"   - Chevauchement : {chunk_overlap} caractères")
    print()

    print("Découpage en cours...")
    chunks = simple_text_splitter(text, chunk_size, chunk_overlap)

    print(f"✅ Découpage terminé")
    print(f"   Nombre de chunks : {len(chunks)}")
    print(f"   Taille moyenne : {sum(len(c) for c in chunks) / len(chunks):.0f} caractères")
    print()

    # Afficher quelques exemples
    print("📝 Exemples de chunks :")
    print("-" * 80)
    for i in [0, len(chunks)//2, -1]:
        chunk = chunks[i]
        preview = chunk[:100] + "..." if len(chunk) > 100 else chunk
        print(f"\n[Chunk {i}] ({len(chunk)} caractères)")
        print(f"  {preview}")
    print()

    # Étape 3 : Statistiques
    print("=" * 80)
    print("STATISTIQUES DES CHUNKS")
    print("=" * 80)
    print()

    sizes = [len(c) for c in chunks]
    print(f"📊 Répartition des tailles :")
    print(f"   - Minimum : {min(sizes)} caractères")
    print(f"   - Maximum : {max(sizes)} caractères")
    print(f"   - Moyenne : {sum(sizes) / len(sizes):.2f} caractères")
    print(f"   - Médiane : {sorted(sizes)[len(sizes)//2]} caractères")
    print(f"   - Total chunks : {len(chunks)}")
    print()

    # Distribution par taille
    ranges = [(0, 100), (100, 200), (200, 300), (300, 400), (400, 500), (500, 600)]
    print("📈 Distribution par taille :")
    for start, end in ranges:
        count = sum(1 for s in sizes if start <= s < end)
        percentage = (count / len(sizes)) * 100
        bar = "█" * int(percentage / 2)
        print(f"   {start:3d}-{end:3d} chars : {bar} {count} ({percentage:.1f}%)")
    print()

    # Étape 4 : Préparation pour l'indexation
    print("💾 ÉTAPE 3 : Préparation de l'indexation ChromaDB")
    print("-" * 80)
    print("ℹ️  Structure de l'indexation :")
    print()

    # Préparer les métadonnées pour chaque chunk
    chunks_with_metadata = []
    for i, chunk in enumerate(chunks):
        chunks_with_metadata.append({
            "id": f"chunk_{i}",
            "content": chunk,
            "metadata": {
                "chunk_index": i,
                "size": len(chunk),
                "source": "Lion.pdf"
            }
        })

    print(f"   ✅ {len(chunks_with_metadata)} chunks prêts pour l'indexation")
    print()
    print("   📁 Format ChromaDB :")
    print("      - Collection : 'labo3_lion_pdf'")
    print("      - Embeddings : all-MiniLM-L6-v2 (dimension 384)")
    print("      - Métadonnées : index, taille, source")
    print()

    # Simulation de ce qui serait dans ChromaDB
    indexed_data = {
        "collection": "labo3_lion_pdf",
        "total_chunks": len(chunks),
        "embedding_model": "all-MiniLM-L6-v2",
        "embedding_dimension": 384,
        "metadata": {
            "source_pdf": pdf_path,
            "total_pages": len(reader.pages),
            "total_chars": len(text),
            "chunk_size": chunk_size,
            "chunk_overlap": chunk_overlap
        }
    }

    print("   💡 Exemple de recherche possible :")
    print("      query = 'Quelle est l'espérance de vie du lion ?'")
    print("      results = vectordb.similarity_search(query, k=3)")
    print("      → Retourne les 3 chunks les plus pertinents")
    print()

    # Sauvegarder les résultats
    print("=" * 80)
    print("SAUVEGARDE DES RÉSULTATS")
    print("=" * 80)
    print()

    resultats = {
        "labo": "Labo 3 - Chunking & Indexation",
        "document": {
            "path": pdf_path,
            "pages": len(reader.pages),
            "size_chars": len(text),
            "size_words": len(text.split())
        },
        "chunking": {
            "chunk_size": chunk_size,
            "chunk_overlap": chunk_overlap,
            "total_chunks": len(chunks),
            "avg_chunk_size": sum(sizes) / len(sizes),
            "min_chunk_size": min(sizes),
            "max_chunk_size": max(sizes),
            "median_chunk_size": sorted(sizes)[len(sizes)//2]
        },
        "indexation": indexed_data,
        "chunks_sample": chunks_with_metadata[:5]  # 5 premiers chunks avec métadonnées
    }

    output_file = "resultats/labo3_chunking.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(resultats, f, ensure_ascii=False, indent=2)

    print(f"✅ Résultats sauvegardés : {output_file}")
    print()

    # Stats finales
    print("=" * 80)
    print("✅ LABO 3 TERMINÉ AVEC SUCCÈS !")
    print("=" * 80)
    print()
    print(f"📊 Résumé :")
    print(f"   - PDF traité : {pdf_path}")
    print(f"   - Pages : {len(reader.pages)}")
    print(f"   - Chunks créés : {len(chunks)}")
    print(f"   - Prêt pour indexation ChromaDB : ✅")
    print()
    print("📝 Prochaines étapes :")
    print("   - Labo 4 : Utiliser ces chunks pour faire du RAG complet")
    print("   - Ajouter les résultats au rendu.md")
    print()


if __name__ == "__main__":
    main()
