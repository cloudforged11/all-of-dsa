import os, glob
import chromadb

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("dsa_notes")

def build_index(notes_dir="notes"):
    docs, ids, metas = [], [], []
    for path in glob.glob(os.path.join(notes_dir, "*.md")):
        name = os.path.basename(path)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        chunks = [c.strip() for c in text.split("\n## ") if c.strip()]
        for k, chunk in enumerate(chunks):
            docs.append(chunk)
            ids.append(f"{name}-{k}")
            metas.append({"source": name})
    if docs:
        collection.upsert(documents=docs, ids=ids, metadatas=metas)
    print(f"Indexed {len(docs)} chunks")

def search_notes(query, n=3):
    res = collection.query(query_texts=[query], n_results=n)
    parts = []
    for doc, meta in zip(res["documents"][0], res["metadatas"][0]):
        parts.append(f"[{meta['source']}]\n{doc}")
    return "\n\n".join(parts)

if __name__ == "__main__":
    build_index()
    print(search_notes("why is bubble sort slow?"))