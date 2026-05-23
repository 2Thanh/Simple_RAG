from router.query_router import QueryRouter
from loaders.txt_loader import TxtLoader
from loaders.pdf_loader import PdfLoader

from chunkers.basic_chunker import BasicChunker

from embeddings.embedding_model import Embedder

from vectordb.chroma_store import ChromaStore

from llm.generator import Generator

# -----------------------------------
# SELECT FILE
# -----------------------------------

file_path = "/content/data.txt"

# file_path = "data/japan.txt"

# -----------------------------------
# CHOOSE LOADER
# -----------------------------------

if file_path.endswith(".txt"):
    loader = TxtLoader()

elif file_path.endswith(".pdf"):
    loader = PdfLoader()

else:
    raise ValueError("Unsupported file type")

# -----------------------------------
# LOAD DOCUMENT
# -----------------------------------

text = loader.load(file_path)

print("\nDOCUMENT LOADED\n")

# -----------------------------------
# CHUNKING
# -----------------------------------

chunker = BasicChunker(
    chunk_size=300,
    overlap=50
)

documents = chunker.chunk(text)

print(f"Created {len(documents)} chunks")

# -----------------------------------
# EMBEDDINGS
# -----------------------------------

embedder = Embedder()

embeddings = embedder.encode(documents)

print("Embeddings created")

# -----------------------------------
# VECTOR DB
# -----------------------------------

vectordb = ChromaStore()

vectordb.add(documents, embeddings)

print("Stored in ChromaDB")

# -----------------------------------
# LOAD LLM
# -----------------------------------

generator = Generator()

# -----------------------------------
# LOAD Router
# -----------------------------------
router = QueryRouter()

# -----------------------------------
# QUESTION LOOP
# -----------------------------------

while True:

    query = input("\nAsk a question: ")

    if query.lower() == "exit":
        break

    # -----------------------------------
    # ROUTER CHECK
    # -----------------------------------

    should_retrieve = router.should_retrieve(query)

    # -----------------------------------
    # NORMAL CHAT MODE
    # -----------------------------------

    if not should_retrieve:

        print("\n[Normal Chat Mode]\n")

        answer = generator.generate(query)

        print("\nANSWER:\n")
        print(answer)

        continue

    # -----------------------------------
    # RAG MODE
    # -----------------------------------

    print("\n[RAG Mode]\n")

    # embed query
    query_embedding = embedder.encode([query])

    # search
    results = vectordb.search(
        query_embedding,
        n_results=1
    )

    # -----------------------------------
    # DISTANCE CHECK
    # -----------------------------------

    distance = results["distances"][0][0]

    print(f"\nDISTANCE: {distance}")

    # if retrieval is weak
    if distance > 1.0:

        print("\n[No relevant context found]\n")

        answer = generator.generate(
            f"""
Please answer this normally:

{query}
"""
        )

        print("\nANSWER:\n")
        print(answer)

        continue

    # -----------------------------------
    # CONTEXT
    # -----------------------------------

    context = "\n".join(
        results["documents"][0]
    )

    print("\nRETRIEVED CONTEXT:\n")
    print(context)

    # -----------------------------------
    # BUILD PROMPT
    # -----------------------------------

    prompt = f"""
Answer the question using ONLY the context below.

If the answer is not in the context,
say:
"I could not find that information."

Context:
{context}

Question:
{query}

Answer:
"""

    # -----------------------------------
    # GENERATE ANSWER
    # -----------------------------------

    answer = generator.generate(prompt)

    print("\nANSWER:\n")
    print(answer)