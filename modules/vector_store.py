from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS


# Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def create_vector_store(evidence):

    documents = []

    for item in evidence:

        document = Document(
            page_content=item["content"],
            metadata={
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "evidence_type": item.get(
                    "evidence_type", "UNCLASSIFIED"
                )
            }
        )

        documents.append(document)

    if not documents:
        return None

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    return vector_store


def retrieve_relevant_evidence(claim, vector_store, k=5):

    if vector_store is None:
        return []

    results = vector_store.similarity_search(
        claim,
        k=k
    )

    evidence = []

    for document in results:

        evidence.append({
            "content": document.page_content,
            "title": document.metadata.get("title", ""),
            "url": document.metadata.get("url", ""),
            "evidence_type": document.metadata.get(
                "evidence_type", "UNCLASSIFIED"
            )
        })

    return evidence