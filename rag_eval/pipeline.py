import ollama

from rag_eval.embeddings import OllamaEmbeddings
from rag_eval.ingestion import load_documents, chunk_text
from rag_eval.vector_store import VectorStore


class RAGPipeline:

    def __init__(
        self,
        generation_model="gemma3:4b",
        knowledge_base="data/knowledge_base"
    ):

        self.generation_model = generation_model
        self.knowledge_base = knowledge_base

        self.embeddings = OllamaEmbeddings()
        self.store = VectorStore()

    def ingest(self):

        documents = load_documents(
            self.knowledge_base
        )

        all_chunks = []

        for document in documents:

            chunks = chunk_text(
                document["content"]
            )

            for index, content in enumerate(chunks):

                all_chunks.append({
                    "source_id": document["source_id"],
                    "chunk_id": index,
                    "content": content
                })

        if not all_chunks:
            raise ValueError("Knowledge base is empty")

        texts = [
            chunk["content"]
            for chunk in all_chunks
        ]

        vectors = self.embeddings.embed_documents(
            texts
        )

        self.store.initialize(
            vector_size=len(vectors[0])
        )

        self.store.add_documents(
            all_chunks,
            vectors
        )

        return len(all_chunks)

    def query(
        self,
        question: str,
        top_k: int = 3
    ):

        query_vector = self.embeddings.embed_text(
            question
        )

        retrieved = self.store.search(
            query_vector,
            top_k
        )

        contexts = [
            point.payload["content"]
            for point in retrieved
        ]

        source_ids = [
            point.payload["source_id"]
            for point in retrieved
        ]

        context = "\n\n".join(contexts)

        prompt = f"""
        Answer the question using only the context below.

        If the context does not contain the answer,
        explicitly say that you don't have enough information.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """

        response = ollama.chat(
            model=self.generation_model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return {
            "question": question,
            "answer": response["message"]["content"],
            "retrieved_contexts": contexts,
            "source_ids": source_ids
        }

p = RAGPipeline()
try:
    print("Indexed chunks:", p.ingest())
finally:
    p.store.client.close()