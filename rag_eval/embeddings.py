import ollama


class OllamaEmbeddings:

    def __init__(
        self,
        model="qwen3-embedding:0.6b"
    ):
        self.model = model

    def embed_text(self, text: str) -> list[float]:
        result = ollama.embed(
            model=self.model,
            input=text
        )

        return result["embeddings"][0]

    def embed_documents(
        self,
        documents: list[str]
    ) -> list[list[float]]:

        result = ollama.embed(
            model=self.model,
            input=documents
        )

        return result["embeddings"]