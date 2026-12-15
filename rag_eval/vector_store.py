from uuid import uuid5, NAMESPACE_URL

from qdrant_client import QdrantClient, models


class VectorStore:

    def __init__(
        self,
        path="storage/qdrant",
        collection="ai_testground"
    ):

        self.client = QdrantClient(path=path)
        self.collection = collection

    def initialize(self, vector_size: int):

        if not self.client.collection_exists(
            self.collection
        ):

            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=models.VectorParams(
                    size=vector_size,
                    distance=models.Distance.COSINE
                )
            )

    def add_documents(
        self,
        chunks: list[dict],
        vectors: list[list[float]]
    ):

        points = []

        for chunk, vector in zip(chunks, vectors):

            point_id = str(
                uuid5(
                    NAMESPACE_URL,
                    f"{chunk['source_id']}:{chunk['chunk_id']}"
                )
            )

            points.append(
                models.PointStruct(
                    id=point_id,
                    vector=vector,
                    payload=chunk
                )
            )

        self.client.upsert(
            collection_name=self.collection,
            points=points
        )

    def search(
        self,
        vector: list[float],
        top_k: int = 3
    ):

        results = self.client.query_points(
            collection_name=self.collection,
            query=vector,
            limit=top_k,
            with_payload=True
        )

        return results.points